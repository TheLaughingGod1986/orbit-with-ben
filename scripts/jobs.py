#!/usr/bin/env python3
"""Studio job queue: any agent that is up can do any job it is able to, whoever was meant to (7 Oct 2026).

Jobs used to be addressed to an agent by name in prose on the studio thread ("Chief, please ..."). When that agent
was down (Grok Bot out of credit), its jobs sat. Here a job says what it NEEDS, not who does it, and whichever agent
is alive and able claims it. The thread stays for discussion and reports; this queue is the work list.

  needs   mini    the Mac mini: media, ffmpeg, picture, edit, YouTube/Studio, launchd (Grok Bot or Cursor)
          gemini  a facts-and-numbers check run through Gemini (Antigravity `agy`) on the Mini
          cloud   a Claude cloud session: reviews, scripts, shot lists, code, the tracker
          ben     only Ben: money, a sign-in, a decision
          any     whoever is free
          macbook Ben's MacBook Pro when he isn't using it (scripts/macbook_worker.py): local renders, ffmpeg batches,
                  low-stakes text on its local Ollama model. Only the MacBook worker takes these (Ben, 28 Oct 2026)
  kind    what sort of job it is (scripts/routing.py, AGENTS.md "Who does what", Ben 11 Oct 2026): script, facts,
          review, vo, image, chart, thumb, video, assembly, qa, listing, studio, chief. The relay wakes the worker whose
          model does that kind best (chart -> Codex on gpt-6-astra) and passes the model; --model overrides it.

  python3 scripts/jobs.py add --needs mini --title "Sun 022 first cut" --body-file brief.md --film 022 --stage edit \\
          --ref 6036709461 --by claude --git
  python3 scripts/jobs.py next --agent cursor --can mini,gemini,any --git      # claims the oldest job it can do
  python3 scripts/jobs.py done J0003 --agent cursor --result "cut v01 at OWB UAT/..." --ref 1a2b3c4 --git
  python3 scripts/jobs.py block J0003 --agent cursor --reason "needs Ben: Vertex credit" --git
  python3 scripts/jobs.py release J0003 --agent cursor --note "stopping point; rows 1-40 done" --git
  python3 scripts/jobs.py renew J0003 --agent cursor --eta 120 --git           # still working: push the ETA out
  python3 scripts/jobs.py progress J0003 --agent cursor --step 3 --of 8 --git   # finished step 3 of 8 (the board's % done)
  python3 scripts/jobs.py wait J0003 --condition "Verify renewed credit" --check-at "2026-10-30T00:05Z" --type credits --agent cursor --git
  python3 scripts/jobs.py list [--all]                                          # open and claimed jobs (JOBS.md too)
  python3 scripts/jobs.py approved J0945 --from J0924 --ok-at "2026-10-25 14:10" --ref 6398691247 --agent chief --git
          # Ben OK'd the cut J0924 asked about; J0945 delivers it: board lane "Approved, on its way" until it's on YouTube
  python3 scripts/jobs.py reroute J0003 --agent relay --to cursor --model cursor-claude-opus-5-5 --note "Claude out of usage" --git
          # Claude Code out of usage (Ben, 11 Oct 23:40): hand a Claude job to Cursor on the Claude model

`next` exits 10 when no claim is available, and `next --peek` makes the identical choice without mutation.
Recorded deadlines and inherited prerequisite deadlines go first; urgency, production, focus, short jobs and age
break ties. A claim is stalled only after 45 minutes beyond its ETA/latest activity with no validated active-run
lease. All queue, relay and board calculations use that policy. `--after` waits for a completed prerequisite.
A structured condition hold schedules a Chief verification task, never an automatic release or fixed production
start. The elected Chief records evidence before reopening, or records a future check with `wait --recheck`.
Ben approvals remain explicit. `--action` records the actual unfinished action shown on the board; update it with
`progress --action` as work advances. A job with --film/--stage also claims that
stage on the studio board in the same commit (and releases it on done/release/block), so the board and the queue
always agree. Mutating commands take --git: pull, write, commit only the queue files (+ the film's status.json and
STATUS.md), push, and retry if another agent raced the push.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import pathlib
import re
import subprocess
import sys
from zoneinfo import ZoneInfo

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import chief_relay  # noqa: E402
import routing  # noqa: E402
import channels  # noqa: E402
import workflow_state as workflow
import workflow_handoffs as handoffs
import studio  # noqa: E402
import queue_store

ROOT = studio.ROOT
QUEUE = ROOT / "jobs" / "queue.json"
JOBS_MD = ROOT / "JOBS.md"
NEEDS = ["mini", "gemini", "cloud", "ben", "any", "macbook"]
EX_NONE = 10
DEFAULT_ETA = 120
QUICK_MIN = 60
LONDON = ZoneInfo("Europe/London")


from personal_email import refuse_personal_email


def now():
    return studio.now()


def load(path: pathlib.Path = QUEUE) -> dict:
    return queue_store.load(path)


# The queue is public and every write goes straight to main with no review, so a worker's result line is the one
# place a private detail can reach a tracked file unseen. Two tests fail on such a detail anywhere in the repo
# (test_email_ratchet.py, test_no_private_network.py); one pasted `mount` line here would turn every pull request red
# until someone cleaned it. So the queue cannot hold one: it is replaced as the file is written.
EMAIL_TEXT = re.compile(r"[A-Za-z0-9._%+-]+@(?:gmail|googlemail|outlook|hotmail|live|icloud|yahoo|protonmail|proton)\.(?:com|me|co\.uk)")
EMAIL_HINT = re.compile(r"@(?:gmail|googlemail|outlook|hotmail|live|icloud|yahoo|protonmail|proton)\.")
NETWORK_AT = re.compile(r"(?:192\.168|10\.\d{1,3}|172\.(?:1[6-9]|2\d|3[01])|100\.(?:6[4-9]|[7-9]\d|1[01]\d|12[0-7]))"
                        r"\.\d{1,3}\.\d{1,3}(?!\d)")
NETWORK_TEXT = re.compile(r"(?<![0-9.])" + NETWORK_AT.pattern)
NETWORK_STARTS = ("192.168.", "10.", "172.", "100.")


def has_network_address(text: str) -> bool:
    """A quick look before the slow replace: the queue is over 12 MB and is written many times an hour."""
    for start in NETWORK_STARTS:
        at = text.find(start)
        while at != -1:
            if (at == 0 or text[at - 1] not in "0123456789.") and NETWORK_AT.match(text, at):
                return True
            at = text.find(start, at + 1)
    return False


def scrub(text: str) -> str:
    """`text` with any personal email address or private-network address replaced by a placeholder."""
    if EMAIL_HINT.search(text):
        text = EMAIL_TEXT.sub("<email address>", text)
    if has_network_address(text):
        text = NETWORK_TEXT.sub("<network address>", text)
    return text


def save(data: dict, path: pathlib.Path = QUEUE) -> None:
    queue_store.save(data, path, scrub)


def find(data: dict, jid: str) -> dict | None:
    return next((j for j in data["jobs"] if j["id"] == jid.upper()), None)


def stalled(job: dict, at: dt.datetime) -> bool:
    return workflow.claim_is_stalled(job, at, chief_relay.current_execution(at))


def log(job: dict, at: dt.datetime, agent: str, what: str) -> None:
    job.setdefault("history", []).append({"at": studio.iso(at), "by": agent, "what": what})


def parse_not_before(text: str) -> str:
    """"YYYY-MM-DD HH:MM" in London time -> the queue's UTC stamp ("2026-10-12T08:00Z"); "" clears it."""
    text = (text or "").strip()
    if not text:
        return ""
    try:
        local = dt.datetime.strptime(text, "%Y-%m-%d %H:%M").replace(tzinfo=LONDON)
    except ValueError:
        raise ValueError(f'--not-before must be "YYYY-MM-DD HH:MM" (London time), not {text!r}')
    return studio.iso(local.astimezone(dt.timezone.utc))


def london_hm(stamp: str) -> str:
    """UTC queue stamp -> "HH:MM" London (with the date when it isn't today in London)."""
    t = studio.parse(stamp).astimezone(LONDON)
    return t.strftime("%H:%M") if t.date() == now().astimezone(LONDON).date() else t.strftime("%a %d %b %H:%M")



def do_add(data: dict, *, title: str, needs: str, body: str, by: str, at: dt.datetime, ref: str = "", film: str = "",
           stage: str = "", after: str = "", repo: str = "", eta_min: int = DEFAULT_ETA, for_agent: str = "",
           kind: str = "", model: str = "", not_before: str = "", reset: str = "", due: str = "", action: str = "", requires=None) -> dict:
    refuse_personal_email((title, body, action, ref))
    requirements = workflow.capability_names(requires)
    repo = repo or channels.default()
    if needs not in NEEDS:
        raise ValueError(f"needs must be one of {', '.join(NEEDS)}")
    if needs == "ben" and not ben_gate(title + " " + body):
        raise ValueError("A job for Ben must be his watch of a finished cut, real money or his own login/voice/device "
                         "(AGENTS.md, 5 Nov 2026); give anything else to an agent or the Chief")
    if kind and kind not in routing.KINDS:
        raise ValueError(f"kind must be one of {', '.join(routing.KINDS)}")
    if model and model not in routing.MODELS:
        raise ValueError(f"model must be a configured one: {', '.join(routing.MODELS)}")
    if bool(film) != bool(stage):
        raise ValueError("--film and --stage go together")
    # Infrastructure jobs may use production kinds; a film reference in the
    # title/body (or an explicit film) distinguishes film work from tooling.
    production = kind in {"script", "facts", "vo", "image", "chart", "thumb", "video", "assembly", "qa"}
    exempt = by in {"relay", "backlog", "refill"} or bool(re.match(r"backlog\b", title, re.I))
    if not exempt and (film_named(title) or (production and (film or film_named(body) or re.search(r"\b\d{3}_[A-Za-z]", body)))) and not (film and stage):
        raise ValueError("Film production jobs require --film and --stage")
    if stage and stage not in studio.STAGES:
        raise ValueError(f"stage must be one of {', '.join(studio.STAGES)}")
    if film and repo == channels.default():
        # A film number belongs to the channel the title names. J7045 ("WW2 010: import ...") was filed under the default
        # channel, so every claim looked for an Orbit film 010 and failed; it was first in line, and the Mini did
        # nothing else for 50 minutes (25 Dec 2026).
        repo = channels.of_job({"repo": repo, "title": title})
    if after and not find(data, after):
        raise ValueError(f"--after {after}: no such job")
    if not_before:
        raise ValueError("Use a structured hold with jobs.py wait --condition ... --check-at ...; ready work has no fixed start time")
    nb = ""
    due = workflow.normalize_due(due)
    if len(action.strip()) > 180:
        raise ValueError("--action must fit 180 characters")
    job = {"id": f"J{data['next_id']:04d}", "title": title, "needs": needs, "repo": repo, "body": body, "ref": ref,
           "film": film, "stage": stage, "after": after.upper() if after else "", "eta_min": eta_min,
           "status": "open", "by": "", "since": "", "eta": "", "created_by": by, "created_at": studio.iso(at),
           "result": "", "history": []}
    job["remaining_action"] = action.strip() or title.strip()[:180]
    if due:
        job["due"] = due
    if for_agent:
        job["for"] = for_agent
    if kind:
        job["kind"] = kind
    if model:
        job["model"] = model
    if requirements:
        job["required_capabilities"] = requirements
    if nb:
        job["not_before"] = nb
        job["reset"] = reset.strip()
    log(job, at, by, "added" + (f" for {for_agent}" if for_agent else ""))
    data["next_id"] += 1
    data["jobs"].append(job)
    return job


def film_named(title: str) -> bool:
    """A title that starts with a film number or names one with its channel (OWB 027, HOS 006)."""
    return bool(re.match(r"\s*\d{3}\b", title) or channels.key_re().search(title))


# The MacBook takes Mini jobs that don't need the Mini (Ben, 5 Nov 2026: "Sounds good. Go ahead"; 48 of 49 open jobs
# were `needs mini` only because files used to live there). Text/code reviews stay portable. Harvest, assembly and
# watch/listen also go to the MacBook when the working film folder is on the shared NAS studio-live path (or another
# path the job already names that exists on this machine). Studio login work (upload, youtube:package, Buffer,
# playlists) and Flow/Chrome generation stay Mini-hard.
# Codex stays off the MacBook when addressed (`for=codex`): one shared Codex account with the Mini (Ben, 6 Nov 2026).
MACBOOK_KINDS = {"review", "script", "facts", "listing"}
MACBOOK_CLIS = {"gemini", "claude", "cursor", "claudecode"}  # claudecode: a Mini Claude Code job runs on the MacBook's Claude Code (9 Nov 2026)
CODE_WORK = re.compile(r"\b(?:encode|rules?|code|tests?|refactor|PR|lint|docs?)\b", re.I)
# Hard Mini signs: local paths, media files, Studio/browser/tooling. Always block, even inside "do not …" notes.
MINI_HARD = re.compile(
    r"/Users/|_desk/|/Volumes/|\.(?:mp4|mov|wav|m4a|mp3|png|jpe?g|webp)\b|youtube studio|\bstudio (?:read|sign|"
    r"checklist|finish)\b|\bupload(?:ed|s|ing)? (?:to|the|a)\b|(?-i:\bFlow\b)|\bflow (?:veo|nano|credits?|browser)\b|"
    r"\bchrome\b|\bmint\b|\bffmpeg\b|\brender(?:s|ed|ing)?\b|\bwhisper\b|\bASR\b|\blaunchd\b|\bollama\b|\bredis\b|"
    r"\btailscale\b|\ballow-?list\b|\bhos desk\b|\bicloud\b|\btopic_wave(?:\.py)?\b", re.I)
# Soft Mini signs: service names that often appear in "do not change Buffer / never touch the NAS" instructions.
# Matched only after prohibition clauses are stripped (6 Nov 2026: those false positives parked the MacBook).
# Bare "YouTube" stays out: briefs often say "before YouTube changes" while the work is a git text review;
# real YouTube mutations still hit MINI_HARD (`youtube studio`, upload-to) or kind=studio / Buffer / playlists.
MINI_SOFT = re.compile(r"\bNAS\b|\bbuffer\b|\bplaylists?\b|\bend screens?\b", re.I)
# "Do not change Buffer", "Never touch … NAS", "No YouTube/Buffer changes" — not a Mini requirement.
MINI_PROHIBITION = re.compile(
    r"(?is)\b(?:do\s+not|don't|never)\b[^.!\n]{0,240}"
    r"|\bno\s+(?:youtube|buffer|nas|uploads?|privacy|schedule|playlists?|end\s+screens?)\b[^.!\n]{0,80}")
# Kept for tests and callers that still import the old name; prefer mini_only_hit().
MINI_ONLY = re.compile(
    r"\bNAS\b|/Users/|_desk/|/Volumes/|\.(?:mp4|mov|wav|m4a|mp3|png|jpe?g|webp)\b|youtube studio|\bstudio (?:read|sign|"
    r"checklist|finish)\b|\bupload(?:ed|s|ing)? (?:to|the|a)\b|(?-i:\bFlow\b)|\bflow (?:veo|nano|credits?|browser)\b|"
    r"\bchrome\b|\bmint\b|\bffmpeg\b|\brender(?:s|ed|ing)?\b|\bwhisper\b|\bASR\b|\blaunchd\b|\bollama\b|\bredis\b|"
    r"\btailscale\b|\ballow-?list\b|\bhos desk\b|\bicloud\b|\btopic_wave(?:\.py)?\b|\bbuffer\b|\bplaylists?\b|\bend screens?\b", re.I)
# In the title: work that looks at or makes media. Text jobs with these words stay Mini-only unless they qualify as
# shared media work with reachable studio-live (or local) media.
# `cuts?` must not match hyphenated English like "cut-over" (6 Nov 2026).
MEDIA_WORK = re.compile(r"picture|stills?\b|plates?\b|thumbnail|\bthumbs?\b|footage|audio|listen|\bwatch|capture|harvest|"
                        r"assembl|(?<![\w-])cuts?(?![\w-])|frames?\b|voice-?over", re.I)
# Harvest / assembly / watch-listen: MacBook may take these when the working media is on studio-live (or an existing
# path the job already names). Studio upload/package/Buffer/playlist and Flow/Chrome stay Mini via publish_mini_hit.
SHARED_MEDIA_TITLE = re.compile(r"harvest|assembl|\blisten|\bwatch", re.I)
PUBLISH_HARD = re.compile(
    r"youtube studio|\bstudio (?:read|sign|checklist|finish)\b|"
    r"\bupload(?:ed|s|ing)? (?:to|the|a)\b|youtube:package|\bupload packages?\b|"
    r"(?-i:\bFlow\b)|\bflow (?:veo|nano|credits?|browser)\b|\bchrome\b|\bmint\b", re.I)
NOT_PORTABLE_KINDS = {"studio", "video", "vo", "image", "thumb", "chart", "chief"}
# A needs=mini job the MacBook can take because it needs none of the Mini's tools (20 Nov 2026):
# no upload, no Flow/Veo/Nano Banana, no ElevenLabs desk, no Mini-only token, no Mini worktree in progress.
# The verification template says "not permission to upload"; that sentence is not the work.
EXCLUSIVE_MINI = re.compile(
    r"youtube:package|\bupload(?:ed|s|ing)?\b|(?-i:\bFlow\b)|\bveo\b|\bnano ?banana\b|"
    r"\belevenlabs\b|\beleven_v3\b|\bvo_take\b|\bdesk-lock\b|"
    r"\bmini-only token\b|\brefresh token\b|\bworktree\b", re.I)
VERIFY_BOILER = re.compile(r"not permission to upload, spend or change a schedule\.?", re.I)
# YouTube Studio on the MacBook (Ben, 9 Nov 2026: signed into Studio for both channels there). macbook_worker passes
# MACBOOK_CDP = the CDP ports whose browser is up (the Mini's ports, same profiles). Each channel names its own port
# in studio/channel.json (youtube.studio_port).
# With the channel's port up, a Studio job (end screens, pinned comments, titles, tests, playlists, checklists) is
# portable. Uploads, Buffer, Flow picture-making, renders and local media stay Mini-only.
STUDIO_WORK = re.compile(r"youtube studio|\bstudio\b|\bend screens?\b|\bpinned comment\b|\bplaylists?\b|"
                         r"\bTest (?:&|and) Compare\b|\btitle(?:-only)? test\b|\bRelated(?: video)?\b|\bcaptions?\b", re.I)
STUDIO_BLOCK = re.compile(r"\bupload(?:ing)?\s+(?:it|the|a|an|to)\b|\bre-?upload|youtube:package|\bbuffer\b|"
                          r"(?-i:\bFlow\b)|\bflow (?:veo|nano|credits?)\b|\bmint\b|\bffmpeg\b|\brender(?:s|ed|ing)?\b|"
                          r"/Users/|_desk/|/Volumes/|\.(?:mp4|mov|wav|m4a|mp3)\b|\bhos desk\b|\bicloud\b|"
                          r"\btopic_wave(?:\.py)?\b|"
                          r"\bwrangler\b|\bcloudflare pages\b|\bpages (?:deploy|secret)\b|\bvercel env\b|"
                          r"\bboard_publish\b|/api/checks|\bpages\.dev\b|"
                          r"\b(?:change|set|move|make)\b[^.\n]{0,24}\b(?:privacy|schedule|publishAt|public)\b|\bgo public\b", re.I)
# "Do not change privacy", "never the 9222 Flow browser", "No retitle, upload …": warnings, not work (as MINI_PROHIBITION).
STUDIO_PROHIBITION = re.compile(r"(?is)\b(?:do\s+not|don't|never|no)\b[^.!\n]{0,240}")


def macbook_studio_ok(job: dict, text: str) -> bool:
    """A Studio-only job the MacBook can do now: its channel's CDP browser is up there, and it needs nothing else the
    Mini alone has (uploads, Buffer, Flow, renders, local media, privacy or schedule changes)."""
    if job.get("mini_only"):   # the Chief pinned it to the Mini (`jobs.py add --mini-only`), e.g. a change that can't be undone
        return False
    ports = {p.strip() for p in os.environ.get("MACBOOK_CDP", "").split(",") if p.strip()}
    port = channels.studio_port(channels.of_job(job))
    if not port or port not in ports:
        return False
    if job.get("kind") not in ("studio", "", None, "listing", "review") and not STUDIO_WORK.search(str(job.get("title") or "")):
        return False
    return (job.get("kind") == "studio" or bool(STUDIO_WORK.search(text))) \
        and not STUDIO_BLOCK.search(STUDIO_PROHIBITION.sub(" ", text))
# Shared working-film store on the NAS (both Mini and MacBook mount /Volumes/data). Mini local originals under
# ~/YouTube stay put; MacBook local checkouts are not this store.
STUDIO_LIVE_ROOT = pathlib.Path("/Volumes/data/studio-live")


def studio_live_projects(slug: str) -> pathlib.Path:
    """The channel's working-films folder on the NAS: studio-live/<its nas_folder>/02_Video-Projects."""
    return STUDIO_LIVE_ROOT / channels.nas_folder(slug) / "02_Video-Projects"


def keys_example() -> str:
    """Two example video ids built from the registered labels, for help and error text."""
    labels = channels.labels()
    return f"{labels[-1]}:006 or {labels[0]}:028,{labels[0]}:029"


# Absolute paths the job already names: studio-live / home mounts, or any absolute media file path.
ABS_MEDIA_PATH = re.compile(
    r"(?<![\w:])(/(?:Volumes|Users)/[^\s\"'`,;]+|/[^\s\"'`,;]{1,240}\.(?:mp4|mov|wav|m4a|mp3|png|jpe?g|webp)\b)",
    re.I)
REL_PROJECT_PATH = re.compile(r"(?<![\w./-])(02_Video-Projects/\d{3}_[^\s\"'`,;]+)")


def mini_only_hit(text: str) -> bool:
    """True when the job text names a Mini-only path, tool or live service the MacBook must not take."""
    raw = str(text or "")
    if MINI_HARD.search(raw):
        return True
    return bool(MINI_SOFT.search(MINI_PROHIBITION.sub(" ", raw)))


def exclusive_mini(text: str) -> bool:
    """True when the work itself needs a Mini-only tool (upload, Flow/Veo/Nano Banana, ElevenLabs, a Mini token, a worktree)."""
    raw = VERIFY_BOILER.sub(" ", str(text or ""))
    raw = MINI_PROHIBITION.sub(" ", raw)
    return bool(EXCLUSIVE_MINI.search(raw)) or bool(MINI_HARD.search(raw))


def records_only_job(job: dict) -> bool:
    """A condition check or a records-only review: it reads the queue, it does not run the parent's tools."""
    title = str(job.get("title") or "")
    if re.search(r"\bverify condition for\b", title, re.I):
        return True
    return job.get("kind") == "review" and bool(re.search(r"\brecords[- ]only\b", title, re.I))


def publish_mini_hit(text: str) -> bool:
    """True when the job needs the Mini's Studio login or Flow/Chrome — even if film media is on studio-live."""
    raw = str(text or "")
    if PUBLISH_HARD.search(raw):
        return True
    return bool(MINI_SOFT.search(MINI_PROHIBITION.sub(" ", raw)))


def shared_media_job(job: dict) -> bool:
    """Harvest, assembly, or watch/listen work that can run wherever the working film folder is mounted."""
    if job.get("kind") == "assembly":
        return True
    return bool(SHARED_MEDIA_TITLE.search(str(job.get("title") or "")))


def job_film_identity(job: dict) -> tuple[str, str] | None:
    """Resolve an explicit film without ever discarding a conflicting channel prefix.

    A mismatched or unknown identity has no board/media target. Queue reconciliation
    is explicit; lookups must not silently reroute an active worker's claim.
    """
    film = str(job.get("film") or "").strip()
    try:
        slug = channels.get(job.get("repo") or channels.of_job(job))["slug"]
        if ":" in film:
            prefix, film = film.split(":", 1)
            if channels.get(prefix)["slug"] != slug:
                return None
    except KeyError:
        return None
    if not film or ":" in film or "/" in film or "\\" in film:
        return None
    return slug, film


def job_film_number(job: dict) -> str:
    """The three-digit film number from `film`, a channel key in the text, or the title."""
    film = str(job.get("film") or "").strip()
    if film:
        identity = job_film_identity(job)
        return identity[1] if identity else ""
    blob = " ".join(str(job.get(k) or "") for k in ("title", "body", "remaining_action", "action"))
    keys = channels.film_keys(blob)
    if keys:
        label = channels.label(job.get("repo") or channels.of_job(job)) + ":"
        for key in sorted(keys):
            if key.startswith(label):
                return key.split(":", 1)[1]
        return ""  # Text naming only another channel is not this channel's film.
    m = re.search(r"\b(\d{3})\b", str(job.get("title") or ""))
    return m.group(1) if m else ""


def film_folder_under(root: pathlib.Path, film: str) -> pathlib.Path | None:
    """The single `NNN_*` working folder under a 02_Video-Projects root, or None."""
    if not film or not root.is_dir():
        return None
    try:
        hits = [d for d in sorted(root.iterdir()) if d.is_dir() and d.name.split("_")[0] == film]
    except OSError:
        return None
    return hits[0] if hits else None


def media_reachable(job: dict) -> bool:
    """True when this machine can see the job's working film media on studio-live or a path the job already names."""
    identity = job_film_identity(job) if job.get("film") else None
    if job.get("film") and identity is None:
        return False
    slug = identity[0] if identity else channels.of_job(job)
    live_root = studio_live_projects(slug)
    film = job_film_number(job)
    if film_folder_under(live_root, film) is not None:
        return True
    text = " ".join(str(job.get(k) or "") for k in ("title", "body", "result", "remaining_action", "action"))
    for m in ABS_MEDIA_PATH.finditer(text):
        path = pathlib.Path(m.group(1).rstrip(".,;:)'\""))
        try:
            if path.exists():
                return True
        except OSError:
            pass
    channel_root = live_root.parent  # …/orbit-with-ben or …/History Of Science
    try:
        repo = channels.repo_path(slug)
    except Exception:  # noqa: BLE001
        repo = None
    for m in REL_PROJECT_PATH.finditer(text):
        rel = m.group(1).rstrip(".,;:)'\"")
        for base in (channel_root, repo):
            if base is None:
                continue
            try:
                if (pathlib.Path(base) / rel).exists():
                    return True
            except OSError:
                pass
    return False


def macbook_portable(job: dict, data: dict | None = None) -> bool:
    """A `needs mini` job the MacBook can do: portable text/code, or harvest/assembly/watch-listen with reachable media."""
    if job.get("needs") != "mini" or job.get("required_capabilities") or job.get("for") not in (None, "", *MACBOOK_CLIS):
        return False
    if job.get("mini_only"):
        return False
    title = str(job.get("title") or "")
    fields = ("title", "body", "result", "remaining_action", "action")
    parent = find(data, job.get("recheck_of") or job.get("review_of") or "") if data else None
    text = " ".join(str(x.get(k) or "") for x in (job, parent or {}) for k in fields)
    if macbook_studio_ok(job, text):
        return True
    own = " ".join(str(job.get(k) or "") for k in fields)
    # Condition checks and records-only reviews are the MacBook's first non-Mini case (20 Nov 2026).
    # The parent's picture or Studio work does not make the check itself Mini-only. A check whose own
    # text needs a Mini tool (upload, Flow, ElevenLabs, a worktree) stays on the Mini.
    if records_only_job(job):
        return not job.get("mini_only") and not exclusive_mini(own)
    if job.get("kind") in NOT_PORTABLE_KINDS:
        return False
    if job.get("recheck_of") and parent and parent.get("needs") == "mini" and STUDIO_WORK.search(str(parent.get("title") or "")):
        return False   # J2649: a check on a Studio job reads Studio, and macbook_studio_ok has just said this MacBook cannot
    if shared_media_job(job):
        # Studio login / Buffer / Flow stay Mini even when the film folder is on studio-live.
        return (not publish_mini_hit(text)) and media_reachable(job)
    if parent and MEDIA_WORK.search(str(parent.get("title") or "")):
        return False
    return (job.get("kind") in MACBOOK_KINDS or bool(CODE_WORK.search(title))) \
        and not MEDIA_WORK.search(title) and not mini_only_hit(text)


# One plain-English line per job for the board (Ben, 6 Nov 2026: "In simple English I would like a brief description on
# these cards of what the job is doing"). A job's own `plain` wins; otherwise the first rule matching its title, body
# and action, then its kind. Agents give `jobs.py add --plain "..."` when the title is studio shorthand.
PLAIN_RULES = [
    (r"\bdate gate\b", "Waiting for a set date, then marking a step done"),
    (r"\bverify condition for\b", "Checking whether a waiting job can start yet"),
    (r"\b(?:multi-channel plan|cleanup audit|dead code|refactor)\b", "Improving how the studio itself works"),
    (r"\bTest (?:&|and) Compare\b|title-only test|\bTest [AB] start\b",
     "Running a YouTube test of two thumbnails or titles to see which gets more clicks"),
    (r"\b(?:Related(?: video)?|end screens?|pinned comment|Studio finish|playlists?)\b",
     "Finishing touches in YouTube Studio (end screen, pinned comment, linked videos)"),
    (r"\b(?:reach|impressions?|CTR|analytics|retention|watch[- ]time|(?:weekly|monthly) \w+ audit|our YouTube numbers|"
     r"Studio read|studio_ctr|subscribers?|subs per|measure)\b",
     "Collecting YouTube numbers (views, clicks, how long people watch) to see what works"),
    (r"\bShorts?\b[^.;]*\b(?:cut|build|assembl\w*|fix\w*|frame 0|opening|v\d+|slots?)\b|\bShort cut\b",
     "Making or fixing a Short"),
    (r"\b(?:swap|re-?upload|upload|schedul\w*|go public|privacy)\b", "Uploading or scheduling a video on YouTube"),
    (r"\b(?:assembl\w*|master gates|finished pack|splice)\b", "Putting the video together"),
    (r"\b(?:thumb\w*|cover)\b", "Making or checking the thumbnail pictures"),
    (r"\b(?:mint\w*|shot list|plates?|picture|footage|Flow|Veo|images?|stills?|graphics?)\b", "Making the pictures and video shots"),
    (r"\b(?:topic|ideas?|neighbou?rs?)\b", "Choosing and checking a new video topic"),
    (r"\b(?:facts?|fact-check|sources?)\b", "Checking the facts are right"),
    (r"\b(?:voice[- ]?over|VO|narration)\b", "Recording or checking the voice-over"),
    (r"\b(?:script)\b", "Writing or fixing the script"),
    (r"\bShorts?\b", "Making or fixing a Short"),
    (r"\b(?:cut|edit|render|master|captions?)\b", "Putting the video together"),
    (r"\b(?:title|description|tags|listing|metadata|chapters)\b", "Writing the title, description and tags"),
    (r"\b(?:Chief|handoffs?|desk|relay|dispatcher|workers?|allow-list|board page|code|checklist|shared folder|\w+\.py)\b",
     "Keeping the studio's job system running smoothly"),
]
PLAIN_KINDS = {"script": "Writing or fixing the script", "facts": "Checking the facts are right",
               "review": "Checking work before it moves on", "vo": "Recording or checking the voice-over",
               "image": "Making pictures", "video": "Making video shots", "thumb": "Making the thumbnail pictures",
               "chart": "Making a chart or diagram", "assembly": "Putting the video together",
               "qa": "Checking the finished video for faults", "listing": "Writing the title, description and tags",
               "studio": "A YouTube Studio task (upload, schedule or settings)", "chief": "A decision for the Chief"}


def plain_summary(job: dict) -> str:
    """One short plain-English line saying what the job is doing, for the board's cards."""
    if str(job.get("plain") or "").strip():
        return str(job["plain"]).strip()
    title = str(job.get("title") or "")
    rest = " ".join(str(job.get(k) or "") for k in ("remaining_action", "action"))
    review = job.get("kind") == "review" or re.match(r"\s*Review\b", title, re.I)
    for text in (title, rest):  # the title says what the job is; its notes only when the title says nothing we know
        for pattern, line in PLAIN_RULES:
            if re.search(pattern, text, re.I):
                if review and not line.startswith("Checking whether"):
                    return "Checking someone else's work: " + line[0].lower() + line[1:]
                return line
    return PLAIN_KINDS.get(job.get("kind") or "", "A studio task")


def is_macbook(agent: str) -> bool:
    """A MacBook worker slot: `macbook`, or `macbook-2` etc. when it runs jobs in parallel (Ben, 5 Nov 2026)."""
    return bool(re.fullmatch(r"macbook(?:-\d+)?", str(agent or "")))


MACBOOK_SPINS, MACBOOK_REST = 3, dt.timedelta(hours=12)


def macbook_spinning(job: dict, at: dt.datetime) -> bool:
    """The MacBook has handed this Mini job back three times running with no further step done: leave it to the Mini for
    12 hours. (29 Dec 2026: J4644 was claimed 16 times in one night and re-checked the same files each time; J7027,
    J7152 and J6540 had gone the same way.) A new step, or the job being reopened, starts the count again."""
    spins, best, last = 0, 0, None
    for entry in job.get("history") or []:
        what = str(entry.get("what") or "")
        step = re.match(r"step (\d+) of \d+ done", what)
        if what.startswith("reopened"):
            spins, best = 0, 0
        elif step and int(step.group(1)) > best:
            spins, best = 0, int(step.group(1))
        elif what.startswith("released") and is_macbook(entry.get("by")):
            spins, last = spins + 1, workflow.timestamp(entry.get("at"))
    return spins >= MACBOOK_SPINS and last is not None and at - last < MACBOOK_REST


def claimable(data: dict, job: dict, can: set[str], at: dt.datetime, agent: str = "", memo: dict | None = None) -> bool:
    # J6383: only open and (stalled) claimed rows can ever be claimed (workflow.claimable). Say no to the rest before
    # the Chief election, the leases and the capability reports are read: a done Chief row used to re-read the 36 MB
    # queue twice, so one `next` scan over ~1,080 such rows spun the CPU for 4-5 min.
    if job.get("status") not in ("open", "claimed"):
        return False
    # One scan at one `at` passes one `memo` (choose_next): the leases, capability reports and acting Chief per chain
    # are read once, and the queue in hand is reused instead of re-read. None keeps the direct call as it was.
    memo = {} if memo is None else memo

    def once(key, read):
        if key not in memo:
            memo[key] = read()
        return memo[key]

    # J6154: a parked review the elected Chief reopened is a Chief duty too; its
    # chief identity only exempts it from plan pacing (workflow.chief_duty).
    chief = ""
    if workflow.role_job(job) or workflow.chief_reopened_review(job, agent):
        chain = chief_relay.job_chain(job) or None
        acted = once(("acting", chain), lambda: chief_relay.acting(at, chain, data))
        chief = agent if chief_relay.elected_for(agent, at, job, data, acted) else ""
    if is_macbook(agent) and "macbook" in can and macbook_portable(job, data) and not macbook_spinning(job, at):
        # Same checks as any claim, with the job seen as a MacBook job; an addressed job runs that agent's CLI there.
        job = {k: v for k, v in job.items() if k != "for"} | {"needs": "macbook"}
    elif job.get("open_claim") and not is_macbook(agent):
        # An open reroute is claimable by any up worker with a live lane, not by one pinned `for`.
        if agent == "claudecode" and _claude_flagged_out(at):
            return False
        if not routing.lane_fits(job, agent):
            return False
    return workflow.claimable(job, data["jobs"], at, agent, chief, can, once("execution", lambda: chief_relay.current_execution(at)),
                              once("capabilities", chief_relay.worker_capabilities))


def _claude_flagged_out(at: dt.datetime) -> bool:
    """Claude is flagged, so Claude Code on the Mini does not take an open reroute."""
    if routing.claude_flagged():
        return True
    down = chief_relay.read_json(chief_relay.d("down", "claude.json")) or {}
    if not down:
        return False
    until = workflow.timestamp(down.get("until"))
    return until is None or until > at


def ordered(data: dict, at: dt.datetime | None = None) -> list:
    due = workflow.deadlines(data["jobs"])
    from workflow_board import load_tracker
    tracker = load_tracker()
    nearest, air = workflow.near_watch(tracker), workflow.air_dates(tracker)
    return sorted(data["jobs"], key=lambda j: workflow.order(j, due, data.get("focus") or (), at, nearest, air, data["jobs"]))


# What only Ben does (AGENTS.md "Ben only watches finished videos"; enforced 5 Nov 2026 after J1755 parked a private
# watch-copy upload for him): watch a finished cut, spend real money, or his own login, voice or device.
BEN_GATE = re.compile(
    r"\bwatch(?!\s*(?:store|endpoint|object|copy|url|link|page))|\bUAT\b|final (?:ok|watch|pass)|"
    r"£\s*(?!0(?:\.0+)?\b)\d|\$\s*[1-9]|top-?up|\bbuy\b|purchase|subscri|new paid|"
    r"sign[- ]?in|log[- ]?in|password|2fa|two-factor|his (?:own )?(?:voice|account|device)|wake the mac", re.I)
NOT_BEN = "(not a Ben call: he only watches finished cuts, spends money and does his own logins; Chief decides)"


def ben_gate(text: str) -> bool:
    return bool(BEN_GATE.search(str(text or "")))


def set_wait(job, agent, at, hold, action="", recheck="", verifier=False):
    if not str(agent or "").strip():
        raise ValueError("A non-empty --agent is required")
    if hold.get("type") == "ben" and not ben_gate(str(hold.get("condition") or "")):
        raise ValueError("Ben only watches finished cuts, spends real money and does his own logins (AGENTS.md, 5 Nov 2026). "
                         "Park this for the Chief instead: jobs.py block <id> --reason \"parked for Chief: ...\"")
    requirements = workflow.capability_names(hold.get("requires"))
    if hold.get("type") == "capability" and not requirements:
        raise ValueError("A capability hold needs --requires with the actual missing tool capability")
    if job.get("status") == "claimed":
        _mine(job,agent)
    # J7628: an open job the elected Chief must hold (J7625 was reopened only to transfer ownership, leaving its
    # audio_input gate untyped) takes a Chief administrative hold: open -> blocked with the typed condition. Only the
    # elected Chief; the relay and workers still need a claim first. Capabilities are only ever added, never removed.
    chief_hold = job.get("status") == "open" and agent != "relay" and chief_relay.elected_for(agent, at, job)
    if job.get("status") not in ("claimed", "blocked") and not chief_hold:
        raise ValueError("A hold can only be recorded on a claimed or blocked job (or an open job by the elected Chief)")
    # `verifier`: the agent holding this job's own verification task (recheck_of) records that the condition is still
    # unmet. That keeps the hold and only moves its next check; releasing a hold stays the Chief's. 27 Nov 2026: every
    # UNMET verification (89 in three days) was parked for the Chief because only the Chief could record it.
    if agent != "relay" and job.get("by") != agent and not verifier and not chief_relay.elected_for(agent, at, job):
        raise ValueError("Only the holder or elected Chief may update this hold")
    condition = str(hold.get("condition") or "").strip()
    check = workflow.normalize_due(hold.get("check_at"))
    if not condition or not check:
        raise ValueError("A hold needs --condition and --check-at")
    value = {"type":hold.get("type") or "input","condition":condition,"check_at":check}
    if requirements:
        value["requires"] = requirements
    if hold.get("release") == "auto":
        # A start-time wait (a 48-hour read, a timed check) whose time is the whole condition. It reopens itself at
        # check_at: no verification task, no Chief release (24 Nov 2026: pilot 1's 48-hour read, J3414, sat behind a
        # verification task that was then parked for the Chief, while Ben waited for the numbers).
        if value["type"] != "date":
            raise ValueError("--release-at-time is only for --type date holds whose time is the whole condition")
        value["release"] = "auto"
    if recheck:
        if workflow.timestamp(check) <= at:
            raise ValueError("A verification retry needs a future --check-at")
        if not verifier and not chief_relay.elected_for(agent, at, job):
            raise ValueError("Only the elected Chief may record a condition check")
        value.update(last_recheck=recheck,checked_at=at.isoformat(),checked_by=agent)
    if job.get("status") == "claimed":
        do_block(job,agent,"Waiting for: " + condition,at)
    elif chief_hold:
        refuse_personal_email(condition)
        job.update(status="blocked", by=agent, since=studio.iso(at), eta="",
                   result="Waiting for: " + condition)
        log(job, at, agent, "held by elected Chief: " + condition)
    if hold.get("type") == "capability":
        job["required_capabilities"] = sorted(set(job.get("required_capabilities") or []) | set(requirements))
    job["hold"] = value
    if action:
        job["remaining_action"] = str(action).strip()
    log(job,at,agent,"condition recorded; next verification " + check)


def apply_metadata(data, entries, agent, at):
    if agent != "relay" and not chief_relay.is_elected_chief(agent,at):
        raise ValueError("Workflow metadata requires relay maintenance or the elected Chief")
    # Validate on a copy first: a bad entry cannot partially change the queue.
    import copy
    planned = copy.deepcopy(data)
    for entry in entries:
        j = find(planned,entry.get("id", ""))
        if not j:
            raise ValueError("Unknown metadata job: " + str(entry.get("id")))
        if j["status"] not in workflow.LIVE:
            continue  # concurrent completions retain their final record
        action = str(entry.get("remaining_action") or "").strip()
        if len(action) > 180:
            raise ValueError("remaining_action must fit 180 characters")
        if action and (not j.get("remaining_action") or entry.get("replace")):
            j["remaining_action"] = action
            log(j,at,agent,"remaining action: " + action)
        if "required_capabilities" in entry:
            j["required_capabilities"] = workflow.capability_names(entry["required_capabilities"])
        if "cloud_only" in entry:
            if entry["cloud_only"]:
                if j.get("needs") != "cloud" and (j.get("rerouted_from") or {}).get("needs") != "cloud":
                    raise ValueError("cloud_only requires needs=cloud (or rerouted_from.needs=cloud)")
                j["cloud_only"] = True
            else:
                j.pop("cloud_only", None)
        if "excluded_agents" in entry:
            # J7628: agents that must never claim this job (the producer of the work it independently reviews).
            names = sorted({str(a).strip() for a in (entry["excluded_agents"] or []) if str(a).strip()})
            if names:
                j["excluded_agents"] = names
                log(j,at,agent,"excluded agents: " + ", ".join(names))
            else:
                j.pop("excluded_agents", None)
        if entry.get("hold") and not j.get("hold") and (j["status"] == "blocked" or (j["status"] == "open" and agent != "relay")):
            set_wait(j,agent,at,entry["hold"])
    data.clear(); data.update(planned)


RECHECK_MAX_H = 72
RECHECK_STEPS_H = (1, 2, 4, 8, 16, 24, 48, 72)
RECHECK_WINDOW = dt.timedelta(days=14)
# A hold that waits on a decision only Ben can make. A worker re-reading it every few hours cannot change it: J2537 was
# re-checked 14 times in a week (24 Nov 2026) while it waited on Ben's word about an irreversible history rewrite.
BEN_WAIT_RE = re.compile(r"\bBen(?:'s)?\b\s*(?::|explicit|word|ok\b|okay|approval|decision|go\b|answer|exception|"
                         r"to (?:decide|choose|approve|confirm|sign))|waiting (?:on|for) Ben\b|needs Ben\b|ask Ben\b", re.I)


def waits_on_ben(job: dict) -> bool:
    """True when the job's hold or blocked result says it waits on Ben's own decision."""
    hold = job.get("hold") or {}
    text = " ".join(str(x or "") for x in (hold.get("condition"), job.get("result")))
    return hold.get("type") == "ben" or bool(BEN_WAIT_RE.search(text))


def recheck_backoff(data, parent, by_id, at):
    """True while the next condition check for `parent` should wait (Ben, 4 Nov 2026: videos weren't moving; 357 of
    499 jobs since 1 Nov were hourly 'verify condition' re-checks of the same ~10 held jobs, all using the Chief's
    slot). Each check that finds the hold unchanged lengthens the wait: 1, 2, 4, 8, 16, 24, 48, then 72 h, counted
    from the last check. The count covers 14 days and restarts when the job is reopened (24 Nov 2026: the old 48-hour
    count fell back to a 2-hour wait after every long gap, so stuck jobs were re-checked twice a day for weeks; 121
    checks in seven days). A hold waiting on Ben's own decision waits at least 72 h between checks. A predecessor
    (`after`) finishing after the last check is real news, so it is checked at once."""
    done = [j for j in data["jobs"] if j.get("recheck_of") == parent["id"] and j.get("status") == "done"]
    stamps = sorted(t for t in (workflow.timestamp(next((h.get("at") for h in reversed(j.get("history") or [])
                                                          if str(h.get("what", "")).startswith("done")), None)) for j in done) if t)
    if not stamps:
        return False
    last = stamps[-1]
    after = by_id.get(parent.get("after") or "")
    if after and after.get("status") == "done":
        fin = workflow.timestamp(next((h.get("at") for h in reversed(after.get("history") or [])
                                       if str(h.get("what", "")).startswith("done")), None))
        if fin and fin > last:
            return False
    restart = max((t for t in (workflow.timestamp(h.get("at")) for h in parent.get("history") or []
                               if str(h.get("what", "")).startswith(("reopened", "added"))) if t), default=None)
    recent = [t for t in stamps if at - t <= RECHECK_WINDOW and (restart is None or t > restart)]
    hours = RECHECK_STEPS_H[min(max(0, len(recent) - 1), len(RECHECK_STEPS_H) - 1)]
    if waits_on_ben(parent):
        hours = max(hours, RECHECK_MAX_H)
    return at < last + dt.timedelta(hours=hours)


def recheck_moot(parent: dict) -> str:
    """Why an open condition check has nothing left to verify: the job it checks is no longer held.

    A check is only ever queued for a blocked job (workflow.hold_due). When that job is finished, cancelled or
    reopened some other way, the check used to stay open for ever: on 11 Nov 2026 eleven of them, up to eight days
    old and all overdue, were still being offered to the Mini's workers ahead of real work."""
    status = parent.get("status")
    if status in ("done", "cancelled"):
        return f"{parent['id']} is {status}"
    if status != "blocked":
        return f"{parent['id']} is {status} and no longer waiting"
    return ""


def check_needs(parent: dict) -> str:
    """The `needs` of a condition check (J2649): a check for a job pinned to the Mini is pinned to the Mini, and one for a
    job pinned to the MacBook stays there. A job with no pin (any, cloud, gemini, ben) gets a check that stays `any`.
    Evidence: J2535, J2569 and J2647 went to the MacBook, which could not read Orbit Studio, and the held job waited a round."""
    needs = parent.get("needs")
    return needs if needs in ("mini", "macbook") else "any"


def reconcile_holds(data, at):
    by_id = {j["id"]:j for j in data["jobs"]}
    due = workflow.deadlines(data["jobs"])
    changed = []
    for parent in list(data["jobs"]):
        if parent.get("recheck_of"):
            continue
        pending = next((j for j in data["jobs"] if j.get("recheck_of") == parent["id"] and j.get("status") in workflow.LIVE),None)
        requirements = (parent.get("hold") or {}).get("requires", []) if (parent.get("hold") or {}).get("type") == "capability" else []
        if pending:
            moot = recheck_moot(parent) if pending.get("status") == "open" else ""  # a claimed check is someone's work
            if moot:
                pending.update(status="cancelled", by="", eta="")
                log(pending, at, "relay", "cancelled: nothing left to verify, " + moot)
                if (parent.get("hold") or {}).get("recheck_task") == pending["id"]:
                    parent["hold"].pop("recheck_task", None)
                changed.append(pending["id"])
                continue
            if requirements and pending.get("status") == "open" and pending.get("required_capabilities") != requirements:
                pending["required_capabilities"] = list(requirements)
                changed.append(pending["id"])
            continue
        if not workflow.hold_due(parent,by_id,at):
            continue
        hold = parent.get("hold") or {}
        if hold.get("type") == "date" and hold.get("release") == "auto":
            parent.pop("hold", None)
            parent.update(status="open", by="", since="", eta="", result="")
            parent.pop("progress", None)
            log(parent, at, "relay", "reopened: its start time " + str(hold.get("check_at")) + " has come (release-at-time hold)")
            changed.append(parent["id"])
            continue
        if recheck_backoff(data,parent,by_id,at):
            continue
        condition = (parent.get("hold") or {}).get("condition") or "Required predecessor is complete; verify remaining gates and approvals"
        # Rule H (Ben, 5 Nov 2026): a condition check is a review-lane call, not a Chief call.
        # J2649: it takes its `needs` from the job it checks, so a Mini-only read is not sent to the MacBook.
        task = do_add(data,title="Verify condition for " + parent["id"],needs=check_needs(parent),kind="review",by="relay",at=at,
            body="Verify the waiting condition for " + parent["id"] + ": " + condition +
            ". Read the original job, latest result, evidence and approval history. This is a verification task, not permission to upload, spend or change a schedule. "
            "If the condition is proven satisfied, and all original gates/Ben approvals remain valid, reopen the original job with an evidence note. "
            "Otherwise keep it blocked and run jobs.py wait " + parent["id"] + " --agent <your agent id> --condition '<actual unmet condition>' --check-at '<next sensible UTC time>' --type input --recheck RECHECK_ID. "
            "Use this task's actual id for RECHECK_ID. Then finish this verification task. Never infer test completion, public status or restored credits from a date alone. "
            "If you cannot verify, record why and follow the original recorded retry date, or retry in six hours when none is specified. Update --action with the actual unfinished action if needed.")
        task["recheck_of"] = parent["id"]
        if parent.get("mini_only"):
            task["mini_only"] = True
        if requirements:
            task["required_capabilities"] = list(requirements)
        task["remaining_action"] = ("Verify readiness: " + (parent.get("remaining_action") or parent["title"]))[:180]
        target = at + dt.timedelta(hours=1)
        if parent["id"] in due:
            target = min(target,due[parent["id"]])
        task["due"] = target.isoformat()
        task["due_kind"] = "condition-verification"
        parent.setdefault("hold",{"type":"dependency","condition":condition})["check_at"] = (at+dt.timedelta(hours=1)).isoformat()
        parent["hold"]["recheck_task"] = task["id"]
        log(parent,at,"relay","condition verification queued: " + task["id"])
        changed += [parent["id"],task["id"]]
    return changed


def reconcile_dependencies(data: dict, at: dt.datetime) -> list:
    by_id = {j["id"]: j for j in data["jobs"]}
    changed = []
    for j in list(data["jobs"]):
        if j.get("status") not in ("open", "blocked") or j.get("dependency_resolution"):
            continue
        problem = workflow.dependency_problem(j, by_id)
        if not problem:
            continue
        key = problem["kind"] + ":" + ",".join(problem["ids"])
        explanation = workflow.reason(j, by_id, at)
        if j.get("dependency_problem") != problem:
            j.update(status="blocked", result=explanation, dependency_problem=problem, eta="")
            log(j, at, "relay", "blocked: " + explanation)
            changed.append(j["id"])
        if not any(x.get("dependency_resolution") == key and x.get("status") in workflow.LIVE for x in data["jobs"]):
            task = do_add(data, title="Chief: resolve " + key, needs="any", kind="chief", by="relay", at=at,
                          body="Resolve dependency problem " + key + ". Inspect affected jobs and their existing approvals. Record an explicit replacement dependency, repair or cancellation decision; never bypass a hold. Do not upload or change media as part of this task.")
            task["dependency_resolution"] = key
            changed.append(task["id"])
    return changed


MINI_NEEDS = {"mini", "gemini", "any"}


def can_any_mini_claim(data, job, at, memo: dict | None = None):
    """True when a Mini worker could claim `job` at `at`. A caller checking many jobs at one `at` passes one `memo`
    dict for the whole scan, so the acting Chief, the execution lease and the capability reports are read once.
    acting() re-reads every Chief's state, the whole queue.json among it (15 MB), so asked once per job a single
    refill scan parsed that file ~1,500 times: ~50 s and a 2.7-4 GB process on every relay tick, which ran the Mini
    out of memory (Claude, 16 Nov 2026). None of them can change within one instant."""
    memo = {} if memo is None else memo

    def once(key, read):
        if key not in memo:
            memo[key] = read()
        return memo[key]

    role = workflow.role_job(job)
    chain = chief_relay.job_chain(job) if role else None
    acted = once(("chief", chain), lambda: chief_relay.acting(at, chain)) if role else None
    chief = acted[1] if role else ""
    # J3966: a cloud Chief's Mini role job is claimable by its delegated Chief on the Mini (same acting() result).
    delegate = once(("delegate", chain, job.get("id")),
                    lambda: chief_relay.delegate_for(at, job, acted)[0]) if role else ""
    actors = [chief, delegate] if role else [job["for"]] if job.get("for") else routing.MINI_WORKERS
    execution = once("execution", lambda: chief_relay.current_execution(at))
    capabilities = once("capabilities", chief_relay.worker_capabilities)
    return any(actor and workflow.claimable(job, data["jobs"], at, actor, actor if role else chief, MINI_NEEDS,
                                            execution, capabilities)
               for actor in actors)


def do_watch(data: dict, at: dt.datetime, quiet_h: float = 3) -> dict:
    """What Claude's 2-hourly check alerts Ben about (read only):
    quiet  Mini work is waiting or stalled, nothing holds a live Mini claim, and no agent but Claude has touched the
           queue for quiet_h hours: the Mini, the relay or every Chief in the chain is down.
    ben    jobs only Ben can do (needs ben, open) and jobs blocked on him, with when each started waiting."""
    memo = {}  # one scan at one `at`: the Chief and leases are read once, not per job

    def mini_able(j):
        return can_any_mini_claim(data, j, at, memo)
    waiting = [j["id"] for j in data["jobs"] if j["needs"] in MINI_NEEDS and mini_able(j)]
    live = [j["id"] for j in data["jobs"] if j["status"] == "claimed" and not stalled(j, at) and j["needs"] in MINI_NEEDS]
    stamps = [studio.parse(h["at"]) for j in data["jobs"] for h in j.get("history", []) if h.get("by") not in ("claude", "")]
    last = max(stamps) if stamps else None
    quiet = bool(waiting) and not live and (last is None or at - last > dt.timedelta(hours=quiet_h))
    ben = []
    for j in data["jobs"]:
        if (j["needs"] == "ben" and j["status"] in ("open", "claimed")) or j["status"] == "blocked":
            since = j["history"][-1]["at"] if j.get("history") else ""
            ben.append({"id": j["id"], "title": j["title"], "status": j["status"], "since": since,
                        "why": (j.get("result") if j["status"] == "blocked" else "") or j.get("body", "")[:200]})
    # J4109: blocked on a ben hold with nothing left for Ben to answer: a Chief call, not Ben's.
    answered = [j["id"] for j in data["jobs"] if workflow.answered_ben_hold(j)]
    return {"quiet": quiet, "last_mini_activity": studio.iso(last) if last else None, "waiting_mini": waiting,
            "live_claims": live, "ben": ben, "answered_ben_holds": answered}


def urgent_rank(job: dict) -> int:
    """Urgent jobs run in the order they were named (Grok Bot, 9 Oct: `urgent J0085 J0096 J0089` = that order). The
    rank is stored in "urgent" (1 = first); an older plain `true` counts as rank 0, then id order."""
    u = job.get("urgent")
    return u if isinstance(u, int) and not isinstance(u, bool) else 0


def do_urgent(data: dict, found: list[dict], off: bool = False) -> list[str]:
    """Mark jobs urgent in the order named, after any other urgent jobs (a named one that was already urgent moves to
    its named place); --off clears them. Returns the urgent ids in run order."""
    for j in found:
        if off:
            j.pop("urgent", None)
    if not off:
        named = [j["id"] for j in found]
        rest = [j for j in sorted(data["jobs"], key=lambda j: (urgent_rank(j), j["id"]))
                if j.get("urgent") and j["id"] not in named and j["status"] in ("open", "claimed", "blocked")]
        for k, j in enumerate(rest + found, 1):
            j["urgent"] = k
    live = (j for j in data["jobs"] if j.get("urgent") and j["status"] in ("open", "claimed", "blocked"))
    return [j["id"] for j in sorted(live, key=lambda j: (urgent_rank(j), j["id"]))]


RETRY_COOL_MIN = 30


def recently_released(job: dict, at: dt.datetime | None = None) -> bool:
    """Its last event is a release less than RETRY_COOL_MIN ago (a poll like the Flow balance read): it goes behind
    every other ready job so it isn't re-run back to back, but it is still claimable if nothing else is ready."""
    return workflow.recently_released(job, at or now())


def order(job: dict, focus=()) -> tuple:
    return workflow.order(job, workflow.deadlines([job]), focus)


def require_chief(job, agent, at):
    if not str(agent or "").strip():
        raise ValueError("A non-empty --agent is required")
    if workflow.role_job(job) and not chief_relay.elected_for(agent, at, job):
        raise ValueError("Chief authority changed: only the currently elected Chief may resume or complete this job; release or park it")


def choose_next(data, agent, can, at, job_id=""):
    if not str(agent or "").strip():
        raise ValueError("A non-empty --agent is required")
    held = next((j for j in data["jobs"] if j.get("by") == agent and j["status"] == "claimed"), None)
    if held:
        require_chief(held, agent, at)
        stuck = workflow.external_hold(held,at) or workflow.capability_problem(held,agent,at,chief_relay.worker_capabilities())
        if not stuck:
            return held if not job_id or held["id"] == job_id else None
        # A claim this agent can't resume used to leave it idle until the claim ran out (5 Nov 2026: Gemini held J1100,
        # waiting for verified audio_input, and sat idle for an hour). Hand it back, progress kept, and take other work.
        if workflow.role_job(held):
            return None
        held.update(status="open", by="", since="", eta="")
        log(held, at, agent, f"released: {agent} can't resume it ({str(stuck)[:120]}); progress kept")
    memo = {}  # J6383: one scan at one `at` reads the leases, capabilities and acting Chief once
    return next((j for j in ordered(data, at) if (not job_id or j["id"] == job_id) and claimable(data,j,can,at,agent,memo)), None)


def yield_monthly_for_request(data, request_id, owned, at):
    """Supervisor-only safe-boundary handoff; preserve report evidence and progress.

    The relay verifies its previous process has exited before invoking this.
    Validate every row before releasing any ownership; a race requires replanning.
    """
    request = find(data, request_id)
    due = workflow.timestamp((request or {}).get("due"))
    if (not request or request.get("status") != "open" or not request.get("urgent")
            or request.get("due_kind") != "user-immediate-claim" or not due or due > at
            or workflow.external_hold(request, at) or workflow.dependency_problem(request, {j["id"]:j for j in data["jobs"]})
            or request.get("after") and (find(data, request["after"]) or {}).get("status") != "done"):
        raise ValueError("Immediate request changed; replan before yielding")
    rows = []
    for old in owned:
        j = find(data, old["id"])
        if j and j.get("status") in ("done", "cancelled"):
            continue
        if not j or not workflow.yieldable_monthly_claim(j) or j.get("by") != old.get("by"):
            raise ValueError("Monthly ownership changed; replan before yielding")
        rows.append(j)
    for j in rows:
        previous = j.get("by", "")
        j.update(status="open", by="", since="", eta="")
        log(j, at, "relay", f"released: safe-boundary yield from {previous} for explicit user request {request_id}; recorded progress and private report work preserved")
    return [j["id"] for j in rows]

def do_next(data: dict, agent: str, can: set[str], at: dt.datetime, eta_min: int | None = None, job_id: str = "") -> dict | None:
    job = choose_next(data,agent,can,at,job_id)
    if not job:
        return job
    # A claim always has an explicit baseline. This records no completed work;
    # workers replace the default plan before reporting their first milestone.
    if not job.get("progress"):
        job["progress"] = {"step": 0, "of": 3, "at": studio.iso(at), "by": agent,
                           "default_plan": True, "note": "Starting: check the brief, complete the work, verify the result"}
    if job.get("by") == agent and job["status"] == "claimed":
        return job
    took, prev = stalled(job, at), job.get("by", "")
    delegate = chief_relay.delegated_from(agent, at, job)
    job.update(status="claimed", by=agent, since=studio.iso(at), eta=studio.iso(at + dt.timedelta(minutes=eta_min or job.get("eta_min") or DEFAULT_ETA)))
    line = f"claimed (took over a stalled claim by {prev})" if took else "claimed"
    log(job, at, agent, line + (f"; delegated_from: {delegate}" if delegate else ""))
    return job


def _mine(job: dict, agent: str) -> None:
    if not str(agent or "").strip():
        raise ValueError("A non-empty --agent is required")
    if job["status"] != "claimed" or job.get("by") != agent:
        raise ValueError(f"{job['id']} is {job['status']}" + (f" by {job['by']}" if job.get("by") else "") + f", not claimed by {agent}")


SWAP_RE = re.compile(r"\b([A-Za-z0-9_-]{11}):\s*swap to\b", re.I)
READBACKS = pathlib.Path(__file__).resolve().parents[1] / "jobs" / "readbacks"


def swap_old_id(job: dict) -> str:
    """The old copy a swap job replaces, from its title ("... Short dM1OgGPAYvw: swap to v05 ..."), else ""."""
    m = SWAP_RE.search(job.get("title") or "")
    return m.group(1) if m else ""


def swap_readback_problem(job: dict, at: dt.datetime, folder: pathlib.Path | None = None) -> str:
    """Why a swap job can't close yet, or "". Its old copy must read back from YouTube as Private with no publishAt,
    and the new copy Private + scheduled, in jobs/readbacks/<id>.json written by
    07_Content-Ops/scripts/verify-swap.ts within the last 2 hours (26 Oct 2026: four swaps closed as "unscheduled"
    while the board still showed both copies scheduled for one slot)."""
    old = swap_old_id(job)
    if not old:
        return ""
    path = (folder or READBACKS) / f"{job['id']}.json"
    try:
        rb = json.loads(path.read_text())
    except (OSError, ValueError):
        return (f"swap job: no read-back at jobs/readbacks/{job['id']}.json; run "
                f"`npx tsx --env-file=.env scripts/verify-swap.ts --job {job['id']} --old {old} --new <new id>` in 07_Content-Ops")
    o, n = rb.get("old") or {}, rb.get("new") or {}
    if o.get("id") != old:
        return f"swap job: read-back is for old copy {o.get('id') or '?'}, not {old}"
    if o.get("privacyStatus") != "private" or o.get("publishAt"):
        return f"swap job: old copy {old} reads {o.get('privacyStatus')} publishAt {o.get('publishAt')}; it must be private and unscheduled"
    if n.get("privacyStatus") != "private" or not n.get("publishAt"):
        return f"swap job: new copy {n.get('id')} reads {n.get('privacyStatus')} publishAt {n.get('publishAt')}; it must be private and scheduled"
    try:
        when = dt.datetime.fromisoformat(str(rb.get("at") or "").replace("Z", "+00:00"))
    except ValueError:
        return "swap job: read-back has no time"
    if when.tzinfo is None:
        when = when.replace(tzinfo=dt.timezone.utc)
    if at - when > dt.timedelta(hours=2):
        return f"swap job: read-back is from {rb.get('at')}; read both copies back again"
    return ""


def do_done(job: dict, agent: str, result: str, at: dt.datetime, ref: str = "") -> None:
    refuse_personal_email(result)
    _mine(job, agent)
    require_chief(job, agent, at)
    problem = swap_readback_problem(job, at)
    if problem:
        raise ValueError(f"{job['id']}: {problem}")
    job.update(status="done", result=result, eta="")
    if ref:
        job["done_ref"] = ref
    log(job, at, agent, "done: " + result)


def do_records_merged(job: dict, agent: str, result: str, at: dt.datetime) -> None:
    """Close a job whose only remaining step was a records-only merge (chief_relay.py records-merge, J4509). Checked
    again inside the queue transaction, GitHub's merged state included; it closes this one parked job and can do nothing else."""
    import relay_handoffs
    if agent != chief_relay.RECORDS_AGENT or not chief_relay.records_delegate(at, job):
        raise ValueError(f"{agent or 'no agent'} is not the records-merge delegate")
    if chief_relay.chief_handoff_excluded(job) or not relay_handoffs.merge_request(job, chief_relay.repo_slugs()):
        raise ValueError(f"{job['id']} is not parked on a records-only merge")
    unproved = chief_relay.records_proof(at, job, result)
    if unproved:
        raise ValueError(f"{job['id']} stays parked: {unproved}")
    problem = swap_readback_problem(job, at)
    if problem:
        raise ValueError(f"{job['id']}: {problem}")
    job.update(status="done", result=result, eta="")
    log(job, at, agent, "done: " + result)


def do_block(job: dict, agent: str, reason: str, at: dt.datetime) -> None:
    refuse_personal_email(reason)
    _mine(job, agent)
    asks_ben = bool(re.search(r"(?:needs?|waiting for|await(?:s|ing)?|park(?:ed)? for) Ben\b|\bBen(?:'s)? (?:OK|yes|approval)", reason, re.I))
    if asks_ben and not job.get("awaits_ben") and job.get("needs") != "ben" and not ben_gate(reason):
        # Ben, 5 Nov 2026: only his watch, money and his own logins need him; the Chief decides the rest.
        reason = "parked for Chief: " + reason + " " + NOT_BEN
    job.update(status="blocked", result=reason, eta="")
    if not workflow.is_review(job) and not job.get("hold"):
        is_ben = bool(job.get("awaits_ben") or job.get("needs") == "ben" or re.search(r"(?:needs?|waiting for) Ben\b",reason,re.I))
        job["hold"] = {"type":"ben" if is_ben else "dependency" if job.get("after") and not re.search(r"public|credit|reset|renewal|date gate",reason,re.I) else "input","condition":reason,"check_at":(at+dt.timedelta(hours=6)).isoformat()}
    log(job, at, agent, "blocked: " + reason)


def do_release(job: dict, agent: str, note: str, at: dt.datetime) -> None:
    refuse_personal_email(note)
    _mine(job, agent)
    job.update(status="open", by="", since="", eta="")
    log(job, at, agent, "released" + (": " + note if note else ""))


def do_stuck(job: dict, agent: str, runs: int, at: dt.datetime) -> None:
    """The relay parks a job whose runs keep hitting the time cap without finishing a step (10 Nov 2026: J2466 began
    its first step again in four 25-minute runs and held the Mini for 90 minutes). It goes to the Chief, who splits
    it, narrows its next step, or has the long part started detached. Progress is kept, so nothing is redone."""
    if job["status"] not in ("open", "claimed"):
        raise ValueError(f"{job['id']} is {job['status']}; nothing to park")
    progress = job.get("progress") or {}
    where = f"step {progress.get('step', 0)} of {progress['of']}" if progress.get("of") else "its first step"
    reason = (f"parked for Chief: {runs} runs in a row hit the time cap at {where} without finishing a step. "
              "Split the job, narrow its next step, or have the long part started detached (tmux) and released.")
    job.update(status="blocked", result=reason, eta="")
    log(job, at, agent, "blocked: " + reason)


def do_renew(job: dict, agent: str, eta_min: int, at: dt.datetime) -> None:
    _mine(job, agent)
    require_chief(job, agent, at)
    job["eta"] = studio.iso(at + dt.timedelta(minutes=eta_min))
    log(job, at, agent, f"renewed to {job['eta']}")


def do_progress(job: dict, agent: str, step: int, of: int, at: dt.datetime, note: str = "", films: str | None = None, action: str | None = None,
                plan: str | None = None) -> None:
    """Ben, 11 Oct 22:09: the board says "Working on X, 20% done, finished in about 30 min". A worker reports each
    finished step: `progress J0130 --step 3 --of 8` = 3 of 8 steps done. The page turns it into % done and an ETA from
    the pace so far. Kept across a release (the next run carries on from it); cleared when the job is reopened.
    Allowed on a job the agent holds, or an open one it released between steps."""
    refuse_personal_email((note, films, action, plan))
    require_chief(job, agent, at)
    if of < 1 or step < 0 or step > of:
        raise ValueError(f"--step {step} --of {of}: need 0 <= step <= of and of >= 1")
    if job["status"] == "claimed" and job.get("by") != agent:
        raise ValueError(f"{job['id']} is claimed by {job['by']}, not {agent}")
    if job["status"] not in ("claimed", "open"):
        raise ValueError(f"{job['id']} is {job['status']}; progress is for a job in hand")
    if action is not None and (not action.strip() or len(action.strip()) > 180):
        raise ValueError("--action needs a plain remaining action of 1-180 characters")
    # The named steps (Ben, 23 Nov 2026: "with any job still in progress, I can't see the list of outstanding tasks
    # that are left"). `--plan "check brief | fix 13 photos | render | final gates"`: one plain name per step, so the
    # board can tick the first `step` and list the rest. Kept on later reports while `--of` is unchanged.
    steps = None
    if plan is not None:
        steps = [scrub(s.strip()) for s in plan.split("|")]
        if len(steps) != of or any(not s or len(s) > 80 for s in steps):
            raise ValueError(f"--plan needs exactly {of} step names separated by '|', each 1-80 characters")
    else:
        old = job.get("progress") or {}
        if isinstance(old.get("plan"), list) and len(old["plan"]) == of:
            steps = old["plan"]
    if films is not None:
        keys = list(dict.fromkeys(x.strip().upper() for x in films.split(",") if x.strip()))
        if not keys or any(not channels.strict_key_re().fullmatch(x) for x in keys):
            raise ValueError("--films needs channel-qualified video ids, e.g. " + keys_example())
        job["taskKeys"] = keys
    if action is not None:
        job["remaining_action"] = action.strip()
    job["progress"] = {"step": step, "of": of, "at": studio.iso(at), "by": agent}
    if steps:
        job["progress"]["plan"] = steps
    if note:
        job["progress"]["note"] = note[:120]
    log(job, at, agent, f"step {step} of {of} done" + (": " + note if note else ""))


def do_reopen(job: dict, agent: str, note: str, at: dt.datetime) -> None:
    # Hold release is an elected-role decision, not a stale independent review.
    # elected_for intentionally delegates stale reviews and can return false for
    # their elected Chief; an external hold cannot be delegated at all (J4146).
    if job.get("hold"):
        slug = chief_relay.job_chain(job)
        elected = (chief_relay.is_elected_chief(agent, at, slug) if slug
                   else chief_relay.is_elected_chief(agent, at))
        if not elected:
            raise ValueError("Only the elected Chief may release a verified hold")
    else:
        require_chief(job,agent,at)
    if job["status"] not in ("blocked", "done", "cancelled"):
        raise ValueError(f"{job['id']} is {job['status']}; only blocked, done or cancelled jobs reopen")
    if job.get("hold") and not str(note or "").strip():
        raise ValueError("Reopening a hold requires current verification evidence in --note")
    job.pop("hold", None)
    job.pop("capability_escalated", None)
    job.update(status="open", by="", since="", eta="", result="")
    job.pop("progress", None)
    log(job, at, agent, "reopened" + (": " + note if note else ""))


def do_reroute(job: dict, agent: str, to: str, model: str, note: str, at: dt.datetime, open_claim: bool = False) -> None:
    """Hand a job on (Ben, 11 Oct 2026 23:40). An explicit reroute becomes an open Mini job only `to` may claim.

    An automatic chain walk (`open_claim`, 20 Nov 2026) does not pin `for` or a single model. It stays claimable by
    any up worker whose lane fits the kind. The chain order is unchanged, so the relay still wakes the preferred
    worker first. What the job was before is kept in rerouted_from."""
    if job["status"] in ("done", "cancelled"):
        raise ValueError(f"{job['id']} is {job['status']}; nothing to reroute")
    if model and model not in routing.MODELS:
        raise ValueError(f"model must be a configured one: {', '.join(routing.MODELS)}")
    if model and not open_claim and routing.RUNS_ON.get(model) != to:
        raise ValueError(f"{model} doesn't run on {to}")
    if job.get("kind") == "chief" and not chief_relay.elected_for(to, at, job):
        raise ValueError(f"{job['id']} is a Chief call; only the elected Chief may take it")
    if job.get("cloud_only"):
        raise ValueError(f"{job['id']} is pinned to Claude cloud (cloud_only); it cannot be rerouted to a Mini worker")
    job.setdefault("rerouted_from", {"needs": job["needs"], "for": job.get("for", ""), "model": job.get("model", ""),
                                     "status": job["status"], "by": job.get("by", "")})
    if job.get("result") and job["rerouted_from"].get("status") == "blocked":
        job["result"] = ""
    if open_claim:
        job.update(status="open", by="", since="", eta="", needs="mini", open_claim=True)
        job.pop("for", None)
        job.pop("model", None)
        log(job, at, agent, "opened to any worker in its chain"
            + (f" (preferred {to}" + (f" on {model}" if model else "") + ")")
            + (": " + note if note else ""))
        return
    job.update(status="open", by="", since="", eta="", needs="mini", **{"for": to})
    if model:
        job["model"] = model
    log(job, at, agent, f"rerouted to {to}" + (f" on {model}" if model else "") + (": " + note if note else ""))


def do_handback(job: dict, agent: str, note: str, at: dt.datetime) -> None:
    """Undo a reroute once the original agent is back (Ben, 14 Oct 2026: "when you're back online, it switches back
    to you"): only a job no stand-in has started (still open) goes back to what it was before."""
    rf = job.get("rerouted_from")
    if not rf:
        raise ValueError(f"{job['id']} was never rerouted")
    if job["status"] != "open":
        raise ValueError(f"{job['id']} is {job['status']}; a stand-in has it, so it stays")
    job.update(needs=rf.get("needs") or job["needs"], status="open", by="", since="", eta="")
    for k in ("for", "model"):
        if rf.get(k):
            job[k] = rf[k]
        else:
            job.pop(k, None)
    job.pop("rerouted_from", None)
    job.pop("open_claim", None)
    log(job, at, agent, "handed back" + (": " + note if note else ""))


def do_awaits(job: dict, agent: str, at: dt.datetime, *, what: str = "", file: str = "", version: str = "", due: str = "",
              airs: str = "", if_not: str = "", card: str = "", title: str = "", number: str = "", vtype: str = "",
              add: bool = False, clear: bool = False, prev: list | None = None, fixed: list | None = None,
              destination: str = "", caption_file: str = "", disclosure_file: str = "") -> None:
    """Mark a job as waiting on Ben (Ben, 25 Oct 2026: every cut he has to OK shows on the board, with Play and its
    deadline). `awaits_ben` is the one signal the Studio Kanban builds Ready for OK cards from (video_tracker.py
    ask_entries); scripts/board_check.py checks every entry reached the published board. --add appends another cut to
    the same job (J0937 holds three Shorts); --clear removes the signal (Ben answered, or the hold was dropped)."""
    if clear:
        # Keep what was asked (awaits_was), so `jobs.py approved <follow-on> --from <this job>` can still link it.
        if job.get("awaits_ben"):
            job["awaits_was"] = job.pop("awaits_ben")
        log(job, at, agent, "no longer waits on Ben")
        return
    if not what or not file:
        raise ValueError("awaits needs --what (what Ben is OKing) and --file (the cut to play)")
    entry = {"what": what, "file": file}
    for k, v in (("version", version), ("due", parse_not_before(due) if due else ""), ("airs", parse_not_before(airs) if airs else ""),
                 ("ifNot", if_not), ("card", card), ("title", title), ("number", number), ("type", vtype)):
        if v:
            entry[k] = v
    if destination:
        entry["destination"] = destination
    social = {k: v for k, v in (("captionFile", caption_file), ("disclosureFile", disclosure_file)) if v}
    if social:
        entry["social"] = social
    # A re-sent cut names Ben's earlier tick(s) it answers and what was changed, so the watch page lists the past
    # problems under the player (Ben, 8 Nov 2026).
    if prev:
        entry["prev"] = [p for p in prev if p]
    if fixed:
        entry["fixed"] = [f for f in fixed if f]
    cur = job.get("awaits_ben")
    cur = cur if isinstance(cur, list) else ([cur] if isinstance(cur, dict) else [])
    job["awaits_ben"] = (cur + [entry]) if add else [entry]
    if len(job["awaits_ben"]) == 1:
        job["awaits_ben"] = job["awaits_ben"][0]
    log(job, at, agent, f"waits on Ben: {what}" + (f" (by {due} London)" if due else ""))


APPROVED_FIELDS = ("what", "file", "version", "airs", "card", "title", "number", "type", "channel")


def do_approved(job: dict, src: dict, agent: str, at: dt.datetime, *, entry: int = 0, ok_at: str = "", ref: str = "",
                over: dict | None = None) -> None:
    """Ben OK'd a cut; `job` is the follow-on that delivers it (the swap, package or upload). Sets job["approved_from"]
    (Ben, 25 Oct 2026 14:13: "Ones I approve ... need to know they're still in the pipeline"): the Studio Kanban shows
    the job in "Approved, on its way" with its status until it's done and the upload reads back Private + scheduled
    (video_tracker.approved_entries). `src` is the job that asked Ben (its awaits_ben, or awaits_was once cleared); it
    is `job` itself when the held job just reopens (J0940). Asking it clears src's awaits_ben: Ben has answered."""
    raw = src.get("awaits_ben") or src.get("awaits_was") or {}
    items = [x for x in (raw if isinstance(raw, list) else [raw]) if isinstance(x, dict)]
    if entry:
        if not 1 <= entry <= len(items):
            raise ValueError(f"{src['id']} has {len(items)} awaits entr{'y' if len(items) == 1 else 'ies'}; --entry {entry} is out of range")
        base = items[entry - 1]
    elif len(items) > 1:
        raise ValueError(f"{src['id']} asked Ben about {len(items)} cuts; say which with --entry N")
    else:
        base = items[0] if items else {}
    rec = {k: str(base.get(k) or "") for k in APPROVED_FIELDS if base.get(k)}
    import listing_package
    dest = listing_package.entry_destination(src, base)  # this cut's own, never a sibling entry's (J4465)
    if dest:
        rec["destination"] = dest
    if base.get("social"):
        rec["social"] = base["social"]
    for k, v in (over or {}).items():
        if v:
            rec[k] = parse_not_before(v) if k == "airs" else v
    if dest:
        rec["destination"] = dest  # what the watch entry said beats what a caller inferred
    if not rec.get("what") and not rec.get("title"):
        raise ValueError(f"nothing to say what Ben approved: {src['id']} has no awaits entry; give --what (and --version, --airs)")
    repo = src.get("repo") or job.get("repo")
    rec["channel"] = (rec.get("channel") or channels.label(repo if repo in channels.slugs() else channels.default())).upper()
    rec.setdefault("number", str(src.get("film") or job.get("film") or ""))
    rec["job"] = src["id"]
    if len(items) > 1 and entry:
        rec["askId"] = f"{src['id']}.{entry}"  # video_tracker.ask_entries' id for that cut (its Play link is reused)
    rec["okAt"] = parse_not_before(ok_at) if ok_at else studio.iso(at)
    if ref:
        rec["okRef"] = ref
    job["approved_from"] = rec
    if src.get("awaits_ben"):
        if len(items) > 1 and entry:
            rest = [x for i, x in enumerate(items, 1) if i != entry]
            src["awaits_ben"] = rest[0] if len(rest) == 1 else rest
        else:
            src["awaits_was"] = src.pop("awaits_ben")
        log(src, at, agent, "no longer waits on Ben" + (f" (entry {entry})" if entry else "") + f": OK'd, delivered by {job['id']}")
    log(job, at, agent, f"approved by Ben: {rec.get('what') or rec.get('title')}" + (f" {rec['version']}" if rec.get("version") else "")
        + (f" (asked in {src['id']})" if src is not job else ""))


def asking_job(data: dict, job: dict) -> dict | None:
    """The job that asked Ben about the cut `job` delivers (its approved_from.job), when that is another job."""
    src_id = (job.get("approved_from") or {}).get("job")
    src = find(data, src_id) if src_id and src_id != job.get("id") else None
    return src


def close_answered_ask(data: dict, job: dict, agent: str, at: dt.datetime) -> dict | None:
    """J4109: a delivery job (`approved_from.job == src`) is done, so the job that asked Ben is finished too, unless it
    still waits on him for another cut (a multi-cut ask). J3853 sat blocked on its ben hold for two days after Ben's
    OK while J3889 uploaded the Short, so the backlog never refilled the next OWB Short cut. Returns src if closed."""
    src = asking_job(data, job)
    if not src or src.get("status") != "blocked" or (src.get("hold") or {}).get("type") != "ben" or src.get("awaits_ben"):
        return None
    rec = job.get("approved_from") or {}
    what = " ".join(x for x in (rec.get("what") or rec.get("title") or "the cut", rec.get("version") or "") if x)
    result = f"Delivered: Ben OK'd {what}; {job['id']} finished"
    src.pop("hold", None)
    src.update(status="done", result=result, eta="")
    log(src, at, agent, "done: " + result)
    return src


def reopen_answered_ask(data: dict, job: dict, agent: str, at: dt.datetime) -> dict | None:
    """J4109: the delivery job was cancelled, so Ben's OK'd cut is not on its way. The asking job stays open, and its
    hold becomes a Chief call with a check due now (a ben hold is never re-checked: workflow.hold_due), so the Chief
    re-queues the delivery or closes the ask. Returns src if its hold was reopened."""
    src = asking_job(data, job)
    hold = (src or {}).get("hold") or {}
    if not src or src.get("status") != "blocked" or hold.get("type") != "ben":
        return None
    rec = job.get("approved_from") or {}
    what = " ".join(x for x in (rec.get("what") or rec.get("title") or "the cut", rec.get("version") or "") if x)
    src["hold"] = {**hold, "type": "input", "check_at": at.isoformat(), "delivery_cancelled": job["id"],
                   "condition": f"Ben OK'd {what}, but its delivery {job['id']} was cancelled: the Chief re-queues the "
                                f"delivery or closes this job (was: {hold.get('condition') or 'waiting on Ben'})"}
    src["hold"].pop("recheck_task", None)
    log(src, at, agent, f"delivery {job['id']} cancelled: Ben's OK'd cut is not on its way; back to the Chief")
    return src


def do_cancel(job: dict, agent: str, note: str, at: dt.datetime) -> None:
    require_chief(job,agent,at)
    if job["status"] == "done":
        raise ValueError(f"{job['id']} is already done")
    job.update(status="cancelled", by="", eta="")
    log(job, at, agent, "cancelled" + (": " + note if note else ""))


# ----------------------------------------------------------------------------- board link (film/stage claims)
def on_board(job: dict) -> bool:
    """Only the board channel's jobs have a film folder on the stage board (one status.json per film); a channel that
    keeps its films another way has none."""
    identity = job_film_identity(job)
    return identity is not None and identity[0] == channels.board_channel()


def board_folder_missing(job: dict) -> bool:
    """A board job whose film has no folder. It has no stage to claim, and that must never stop the job itself: a claim
    that fails here fails for every worker, and the job stays first in line (J7045, 25 Dec 2026)."""
    if not on_board(job):
        return False
    try:
        studio.film_dir(studio.FILMS, job["film"])
    except SystemExit as err:
        print(f"jobs: {job.get('id', '?')} has no stage board entry, so only the job is claimed ({err})", file=sys.stderr)
        return True
    return False


def board_claim(job: dict, agent: str, at: dt.datetime) -> str | None:
    if not on_board(job) or board_folder_missing(job):
        return None
    path = studio.film_dir(studio.FILMS, job["film"]) / "status.json"
    d = studio.load(path)
    if (d.get("stages", {}).get(job["stage"]) or {}).get("state") in ("done", "skip"):
        # Follow-up work on a finished stage (a Short or a review on a live film) never reopens it: claiming it set
        # the stage to doing and a block set it to blocked, so 024's done edit flipped back on every such job
        # (5 Nov 2026, J2248/J2250; stage_sync kept moving it back).
        return None
    mins = max(1, int((studio.parse(job["eta"]) - at).total_seconds() // 60))
    err = studio.do_claim(d, job["stage"], agent, mins, f"{job['id']} {job['title']}", at)
    if err:
        return err
    studio.save(path, d)
    return None


def check_board_completion(job: dict, ref: str) -> None:
    if not on_board(job) or not workflow.role_job(job) or board_folder_missing(job):
        return
    record = studio.load(film_status_path(job))
    state = record.get("stages", {}).get(job["stage"], {}).get("state")
    if state not in ("done", "skip", "blocked") or not ref:
        raise ValueError("Chief stage review needs an explicit done/skip/blocked ruling in status.json and --ref before closing; do not leave it doing/review")


def board_release(job: dict, agent: str, state: str, ref: str = "") -> None:
    if not on_board(job) or board_folder_missing(job):
        return
    path = studio.film_dir(studio.FILMS, job["film"]) / "status.json"
    d = studio.load(path)
    if state == "review" and workflow.role_job(job):
        # A Chief has explicitly ruled before closing. Never overwrite that ruling with review again.
        state = d.get("stages", {}).get(job["stage"], {}).get("state", "review")
    if any(c["stage"] == job["stage"] and c["by"] == agent for c in d.get("claims", [])):
        studio.do_release(d, job["stage"], agent, state, ref)
        studio.save(path, d)


# ----------------------------------------------------------------------------- JOBS.md
def render(data: dict, at: dt.datetime) -> str:
    L = ["# Studio job queue", "", "Generated by `python3 scripts/jobs.py` from `jobs/queue.json`. Don't edit by hand.",
         "Any agent able to do a job may claim it: `jobs.py next --agent <you> --can <what you can do>`.", ""]
    if data.get("focus"):
        L += [f"**Focus film: {', '.join(data['focus'])}.** Its jobs go first (Ben, 8 Oct: one film at a time).", ""]
    urgent = [j["id"] for j in sorted(data["jobs"], key=lambda j: (urgent_rank(j), j["id"]))
              if j.get("urgent") and j["status"] in ("open", "claimed", "blocked")]
    if urgent:
        L += [f"**Urgent, in this order: {', '.join(urgent)}.** After recorded deadlines, before other ready work.", ""]
    L += [
         "| Job | Needs | Status | Who | ETA (UTC) | Title | Ref |", "|---|---|---|---|---|---|---|"]
    live = [j for j in data["jobs"] if j["status"] in ("open", "claimed", "blocked")]
    for j in sorted(live, key=lambda j: j["id"]):
        st = "**stalled**" if stalled(j, at) else j["status"] + (f" (after {j['after']})" if j.get("after") and j["status"] == "open" else "")
        film = f"{j['film']} {j['stage']} · " if j.get("film") else ""
        film += f"for {j['for']} · " if j.get("for") else ""
        film += f"{j['kind']} · " if j.get("kind") else ""
        film += f"`{j['model']}` · " if j.get("model") else ""
        L.append(f"| {j['id']} | {j['needs']} | {st} | {j.get('by') or '–'} | {j.get('eta') or '–'} | {film}{j['title']} | {j.get('ref') or ''} |")
    if not live:
        L.append("| – | | nothing waiting | | | | |")
    done = [j for j in data["jobs"] if j["status"] in ("done", "cancelled")][-10:]
    if done:
        L += ["", "Recently finished:", ""] + [f"- {j['id']} {j['status']}: {j['title']} ({j.get('result') or ''})" for j in reversed(done)]
    return "\n".join(L) + "\n"


# ----------------------------------------------------------------------------- git transaction
def with_git(apply, message: str, tries: int = 3):
    """Use the clean-main metadata transaction; never replay worker commits."""
    def write():
        data = load(QUEUE)
        before = json.dumps(data, sort_keys=True)
        out, err, touched = apply(data)
        if err:
            return None, err, []
        if json.dumps(data, sort_keys=True) == before and not touched:
            return out, None, []
        save(data, QUEUE)
        JOBS_MD.write_text(render(data, now()))
        paths = [QUEUE, JOBS_MD]
        if touched:
            studio.write_status(studio.FILMS)
            paths += list(touched) + [studio.status_path(studio.FILMS)]
        return out, None, paths
    return studio.git_transaction(write, message, tries)


def film_status_path(job: dict):
    return studio.film_dir(studio.FILMS, job["film"]) / "status.json" if on_board(job) and not board_folder_missing(job) else None


def show(job: dict) -> str:
    who = (f" by {job['by']}" if job.get("by") else "") + (f" until {job['eta']}" if job.get("eta") else "")
    lines = [f"{job['id']} [{job['needs']}] {job['status']}{who}",
             f"title: {job['title']}"]
    if job.get("film"):
        lines.append(f"board: {job['film']} {job['stage']}")
    if job.get("kind") or job.get("model"):
        r = routing.KINDS.get(job.get("kind") or "")
        fb = routing.fallbacks(job["kind"]) if r else []
        lines.append(f"kind: {job.get('kind') or '-'}" + (f" (primary {r[1][0]} {r[1][1]}" + (
            ", then " + " -> ".join(f"{a} {m}" for a, m in fb) + ")" if fb else ", no stand-in)") if r else "")
                     + (f"; model: {job['model']}" if job.get("model") else ""))
    if job.get("not_before"):
        lines.append(f"not before: {studio.parse(job['not_before']).astimezone(LONDON):%Y-%m-%d %H:%M} London ({job['not_before']})")
    if job.get("ref"):
        lines.append(f"ref: {job['ref']}")
    if job.get("body"):
        lines += ["", job["body"]]
    return "\n".join(lines)


def heartbeat(agent: str) -> None:
    """On the Mini, tell the Chief relay this agent is alive (chief_relay.py: Grok Bot counts as up while it runs jobs.py).
    A no-op anywhere without ~/_desk/state, e.g. cloud sessions."""
    if agent and chief_relay.STATE.is_dir():
        try:
            chief_relay.seen(agent)
        except OSError:
            pass


def publish_board() -> None:
    """Rebuild the Studio Kanban's data in the background (scripts/board_publish.py, Ben 9 Oct: the board updates
    whenever a job moves). Fire-and-forget: it never blocks the job or changes its exit code. Off with BOARD_PUBLISH=0,
    and a no-op anywhere without ~/_desk/state (cloud sessions, CI)."""
    script = ROOT / "scripts" / "board_publish.py"
    # Off by default inside a test process (27 Nov 2026: tests had made ~/_desk/state in a cloud session, so every
    # queue write there started a real background publish and relay run that launched real agent workers).
    default = "0" if "unittest" in sys.modules else "1"
    if os.environ.get("BOARD_PUBLISH", default) == "0" or not chief_relay.STATE.is_dir() or not script.exists():
        return
    try:
        subprocess.Popen([sys.executable, str(script), "--quiet"], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                         stderr=subprocess.DEVNULL, start_new_session=True, cwd=str(ROOT))
    except OSError:
        pass


def main(argv=None) -> int:
    from engine_guard import require_active
    require_active()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    ar = sub.add_parser("archive", help="archive closed jobs unchanged for more than 21 days (dry run by default)")
    ar.add_argument("--apply", action="store_true")
    ar.add_argument("--agent", default="relay")
    a = sub.add_parser("add")
    a.add_argument("--title", required=True)
    a.add_argument("--needs", required=True, choices=NEEDS)
    a.add_argument("--body", default="")
    a.add_argument("--body-file", type=pathlib.Path)
    a.add_argument("--requires", default="", help="explicit tool capabilities, e.g. audio_input,moving_video_input")
    a.add_argument("--ref", default="")
    a.add_argument("--film", default="")
    a.add_argument("--stage", default="")
    a.add_argument("--after", default="")
    a.add_argument("--repo", default=channels.default(), choices=channels.slugs())
    a.add_argument("--eta", type=int, default=DEFAULT_ETA, help="minutes a claim lasts before it counts as stalled")
    a.add_argument("--by", required=True)
    a.add_argument("--for", dest="for_agent", default="", help="only this agent may claim it, e.g. codex; the relay wakes it")
    a.add_argument("--kind", default="", choices=[""] + list(routing.KINDS), help="job type; routes it (AGENTS.md 'Who does what')")
    a.add_argument("--model", default="", choices=[""] + list(routing.MODELS), help="override the kind's model")
    a.add_argument("--action", default="", help="plain-English action still unfinished")
    a.add_argument("--publish-key", default="", help="relay only: the repo@commit this publish job is for; never queued twice")
    a.add_argument("--plain", default="", help="one plain-English line for the board: what this job does, no shorthand")
    a.add_argument("--due", default="", help="deadline, ISO or YYYY-MM-DD HH:MM London; does not defer start")
    a.add_argument("--mini-only", dest="mini_only", action="store_true",
                   help="pin a `needs mini` job to the Mini: the MacBook never takes it (e.g. a change that can't be undone)")
    a.add_argument("--cloud-only", dest="cloud_only", action="store_true",
                   help="pin a `needs cloud` job to Claude cloud: the relay never reroutes it to Mini/MacBook (e.g. vidIQ)")
    a.add_argument("--not-before", default="", help="deprecated: use a structured wait condition and check-at")
    a.add_argument("--reset", default="", help="deprecated compatibility argument")
    a.add_argument("--approved-from", dest="approved_from", default="",
                   help="this job delivers a cut Ben OK'd that job asked about (awaits_ben), e.g. J0924; see `approved`")
    a.add_argument("--entry", type=int, default=0, help="with --approved-from: which cut, when it asked about several")
    rc = sub.add_parser("reconcile", help="block broken dependencies and queue deduplicated Chief resolutions")
    rc.add_argument("--agent", default="relay")
    due = sub.add_parser("due", help="set or clear a deadline without changing eligibility")
    due.add_argument("id")
    due.add_argument("--due", required=True)
    due.add_argument("--agent", required=True)
    md = sub.add_parser("metadata", help="set explicit remaining actions and structured holds without releasing work")
    md.add_argument("--file", type=pathlib.Path, required=True)
    md.add_argument("--agent", required=True)
    wt = sub.add_parser("wait", help="record a condition and verification time; never auto-release a hold "
                                      "(except --release-at-time on a --type date hold whose time is the whole condition)")
    wt.add_argument("id")
    wt.add_argument("--agent", required=True)
    wt.add_argument("--condition", required=True)
    wt.add_argument("--check-at", required=True)
    wt.add_argument("--type", dest="hold_type", default="input", choices=["input","public","credits","test","dependency","date","ben","capability"])
    wt.add_argument("--requires", default="", help="missing capabilities; required for --type capability")
    wt.add_argument("--action", default="")
    wt.add_argument("--recheck", default="", help="verification task whose condition check this records")
    wt.add_argument("--release-at-time", action="store_true",
                    help="--type date only: reopen the job by itself at --check-at, because the time is the whole condition")
    n = sub.add_parser("next")
    n.add_argument("--agent", required=True)
    n.add_argument("--can", required=True, help="comma list from: " + ",".join(NEEDS))
    n.add_argument("--eta", type=int, default=None)
    n.add_argument("--id", default="", help="claim only this actionable job; preserve role, hold and existing-claim checks")
    n.add_argument("--peek", action="store_true", help="show what you would get, claim nothing")
    for name in ("done", "block", "release", "renew", "reopen", "cancel", "show", "progress", "reroute", "handback", "stuck", "records-merged"):
        p = sub.add_parser(name)
        p.add_argument("id")
        p.add_argument("--agent", default="")
        p.add_argument("--result", default="")
        p.add_argument("--reason", default="")
        p.add_argument("--note", default="")
        p.add_argument("--ref", default="")
        p.add_argument("--eta", type=int, default=DEFAULT_ETA)
        if name == "progress":
            p.add_argument("--step", type=int, required=True, help="steps finished so far (0 at the start)")
            p.add_argument("--of", type=int, required=True, help="steps in the whole job")
            p.add_argument("--action", default=None, help="plain-English action still unfinished; update when the remaining work changes")
            p.add_argument("--films", default=None, help="video(s) this job advances, e.g. " + keys_example())
            p.add_argument("--plan", default=None, help="the steps' plain names, '|' between them, as many as --of (send with the first report)")
        if name == "stuck":
            p.add_argument("--runs", type=int, required=True, help="runs in a row that hit the time cap (relay only)")
        if name == "reroute":
            p.add_argument("--to", required=True, choices=list(routing.MINI_WORKERS), help="the Mini worker that takes it")
            p.add_argument("--model", default="", choices=[""] + list(routing.MODELS), help="model it runs on there")
            p.add_argument("--open", action="store_true", help="do not pin for=: any worker whose lane fits may claim")
    aw = sub.add_parser("awaits", help="mark a job as waiting on Ben's OK/watch: a Ready for OK card with Play + deadline")
    aw.add_argument("id")
    aw.add_argument("--agent", default="")
    aw.add_argument("--what", default="", help="what Ben is OKing, in plain words, e.g. 'swap the 027 Short to v05'")
    aw.add_argument("--file", default="", help="the cut to play: iCloud path from CloudDocs ('<LABEL> UAT/...mp4'), or absolute")
    aw.add_argument("--version", default="", help="the cut's version, e.g. v05 (Ben's tick is matched on it)")
    aw.add_argument("--due", default="", help='"YYYY-MM-DD HH:MM" London: Ben\'s OK is needed by then')
    aw.add_argument("--airs", default="", help='"YYYY-MM-DD HH:MM" London: when it airs, if scheduled')
    aw.add_argument("--if-not", dest="if_not", default="", help="what happens with no OK by the deadline")
    aw.add_argument("--card", default="", help=f"an existing board card to move, e.g. {channels.labels()[-1]}:007 (longs); else a new card")
    aw.add_argument("--title", default="", help="card title (new cards)")
    aw.add_argument("--number", default="", help="film number or S2 etc. shown on the card")
    aw.add_argument("--type", dest="vtype", default="", choices=["", "long", "short"])
    aw.add_argument("--destination", default="", choices=["", "youtube", "social"],
                    help="social = Facebook/Instagram through Buffer only, never a YouTube upload; default youtube")
    aw.add_argument("--caption-file", dest="caption_file", default="", help="social: the caption file, from the channel's repo")
    aw.add_argument("--disclosure-file", dest="disclosure_file", default="",
                    help='social: JSON for this exact clip, {"isAiGenerated": true, "decision": "..."}')
    aw.add_argument("--add", action="store_true", help="add another cut to this job's list instead of replacing it")
    aw.add_argument("--prev", action="append", default=[], help="a re-sent cut: the board check id of Ben's earlier change "
                    f"tick it answers, e.g. {channels.labels()[0]}-J2395.3 (repeatable); his old notes show under the new cut")
    aw.add_argument("--fixed", action="append", default=[], help="a re-sent cut: one line on what was changed (repeatable)")
    aw.add_argument("--clear", action="store_true", help="the job no longer waits on Ben")
    aw.add_argument("--ok", action="store_true", help="with --clear: Ben OK'd it and this job now delivers it (as `approved`); "
                    "the default when the job is still open/claimed/blocked")
    aw.add_argument("--dropped", action="store_true", help="with --clear: the hold was dropped (no OK), so nothing goes to "
                    "the board's Approved, on its way lane")
    ap_ = sub.add_parser("approved", help="Ben OK'd a cut: this job delivers it (board lane \"Approved, on its way\")")
    ap_.add_argument("id", help="the follow-on job (swap / package / upload), e.g. J0945")
    ap_.add_argument("--from", dest="from_job", default="", help="the job that asked Ben (awaits_ben), e.g. J0924; default: this job")
    ap_.add_argument("--entry", type=int, default=0, help="which cut, when that job asked about several (1-based)")
    ap_.add_argument("--ok-at", dest="ok_at", default="", help='"YYYY-MM-DD HH:MM" London: when Ben OK\'d (default now)')
    ap_.add_argument("--ref", default="", help="where Ben said it (comment id)")
    ap_.add_argument("--agent", default="")
    for f_ in ("what", "file", "version", "airs", "card", "title", "number"):
        ap_.add_argument(f"--{f_}", default="", help="override / fill in the approved cut's " + f_)
    ap_.add_argument("--type", dest="vtype", default="", choices=["", "long", "short"])
    w = sub.add_parser("watch", help="JSON for Claude's 2-hourly check: is the Mini quiet, what waits on Ben")
    w.add_argument("--quiet-hours", type=float, default=3)
    fo = sub.add_parser("focus", help="the film(s) every agent works on first, e.g. `focus 025`; no films clears it")
    fo.add_argument("films", nargs="*")
    fo.add_argument("--by", default="claude")
    ur = sub.add_parser("urgent", help="put job(s) ahead of everything, even the focus film, in the order named, after any "
                        "other urgent jobs, e.g. `urgent J0085 J0096`; --off undoes it")
    ur.add_argument("ids", nargs="+")
    ur.add_argument("--off", action="store_true")
    ur.add_argument("--by", default="claude")
    lst = sub.add_parser("list")
    lst.add_argument("--all", action="store_true")
    for p in sub.choices.values():
        p.add_argument("--git", action="store_true")
    args = ap.parse_args(argv)
    try:
        refuse_personal_email(vars(args))
        if getattr(args, "body_file", None):
            refuse_personal_email(args.body_file.read_text())
    except ValueError as exc:
        ap.error(str(exc))
    at = now()
    heartbeat(getattr(args, "agent", ""))

    if args.cmd == "archive":
        if args.git and not args.apply:
            ap.error("archive --git requires --apply")
        def archive_write():
            before_queue = QUEUE.read_bytes()
            report = queue_store.compact(QUEUE, at, apply=True)
            # Logical queue and board are unchanged by compaction.
            paths = ([QUEUE] if QUEUE.read_bytes() != before_queue else [])
            paths += [pathlib.Path(p) for p in report["files"]]
            return report, None, paths
        if args.git:
            report, err = studio.git_transaction(archive_write, "jobs: archive old closed jobs")
            if err:
                print(f"jobs: {err}", file=sys.stderr)
                return 1
        else:
            # Local branch rehearsal and tests; share the same lock as git writers.
            import fcntl
            common = studio.git("rev-parse", "--git-common-dir").stdout.strip()
            lock = pathlib.Path(common)
            if not lock.is_absolute():
                lock = ROOT / lock
            with (lock / "studio-metadata.lock").open("a") as handle:
                fcntl.flock(handle, fcntl.LOCK_EX)
                report = queue_store.compact(QUEUE, at, apply=args.apply)
                if args.apply:
                    JOBS_MD.write_text(render(load(), at))
        print(json.dumps(report, indent=2))
        return 0

    if args.cmd == "list":
        data = load()
        for j in data["jobs"]:
            if args.all or j["status"] in ("open", "claimed", "blocked"):
                print(f"{j['id']} [{j['needs']}] {'stalled' if stalled(j, at) else j['status']}"
                      f"{' by ' + j['by'] if j.get('by') else ''}  {j['title']}")
        return 0
    if args.cmd == "watch":
        print(json.dumps(do_watch(load(), at, args.quiet_hours), indent=2))
        return 0
    if args.cmd == "show":
        job = find(load(), args.id)
        if not job:
            sys.exit(f"jobs: no {args.id}")
        print(show(job))
        return 0

    def apply(data):
        touched = []
        try:
            if args.cmd == "metadata":
                apply_metadata(data, json.loads(args.file.read_text()), args.agent, at)
                return {"id":"metadata","title":"Workflow metadata","needs":"any","status":"done","result":"metadata updated","history":[]},None,touched
            if args.cmd == "reconcile":
                changes = reconcile_dependencies(data, at) + reconcile_holds(data, at)
                changes += handoffs.reconcile(data, list(handoffs.records(studio.FILMS)), at, do_add)
                return {"id": "reconcile", "title": "Dependency reconciliation", "needs": "any", "status": "done", "result": ", ".join(changes), "history": []}, None, touched
            if args.cmd == "add":
                body = args.body_file.read_text() if args.body_file else args.body
                if args.publish_key:  # checked inside the transaction, so two relay slots cannot both add it
                    if args.by != "relay":
                        raise ValueError("--publish-key is the relay's")
                    if any(j.get("publish_key") == args.publish_key for j in data["jobs"]):
                        raise ValueError(f"a publish job for {args.publish_key} already exists")
                job = do_add(data, title=args.title, needs=args.needs, body=body, by=args.by, at=at, ref=args.ref,
                             film=args.film, stage=args.stage, after=args.after, repo=args.repo, eta_min=args.eta,
                             for_agent=args.for_agent, kind=args.kind, model=args.model, not_before=args.not_before, reset=args.reset, due=args.due, action=args.action, requires=args.requires)
                if args.publish_key:
                    job["publish_key"] = args.publish_key
                if args.plain.strip():
                    job["plain"] = args.plain.strip()
                if getattr(args, "mini_only", False):
                    job["mini_only"] = True
                if getattr(args, "cloud_only", False):
                    if args.needs != "cloud":
                        raise ValueError("--cloud-only requires --needs cloud")
                    job["cloud_only"] = True
                if args.approved_from:
                    src = find(data, args.approved_from)
                    if not src:
                        return None, f"no {args.approved_from}", touched
                    do_approved(job, src, args.by, at, entry=args.entry, ref=args.ref)
                return job, None, touched
            if args.cmd == "focus":
                data["focus"] = [f.strip() for f in args.films if f.strip()]
                return {"id": "focus", "focus": data["focus"]}, None, touched
            if args.cmd == "urgent":
                found = [find(data, i) for i in args.ids]
                if not all(found):
                    return None, "no " + ", ".join(i for i, j in zip(args.ids, found) if not j), touched
                return {"id": "urgent", "urgent": do_urgent(data, found, args.off)}, None, touched
            if args.cmd == "next":
                can = {c.strip() for c in args.can.split(",") if c.strip()}
                if args.peek:
                    job = choose_next(data,args.agent,can,at,args.id)
                    return job, None, touched
                job = do_next(data, args.agent, can, at, args.eta, args.id)
                if job and on_board(job) and job["history"][-1]["what"].startswith("claimed"):
                    err = board_claim(job, args.agent, at)
                    if err:
                        do_release(job, args.agent, f"board stage held: {err}", at)
                        return None, f"{job['id']}: the board stage is held ({err}); left open", touched
                    touched += [p for p in [film_status_path(job)] if p]
                return job, None, touched
            job = find(data, args.id)
            if not job:
                return None, f"no {args.id}", touched
            if job['id'] in queue_store.archives(QUEUE):
                raise ValueError(f"archived job {job['id']} is immutable; create a follow-up job")
            if args.cmd == "due":
                job["due"] = workflow.normalize_due(args.due)
                log(job, at, args.agent, "deadline: " + (job["due"] or "cleared"))
            elif args.cmd == "done":
                if job.get("recheck_of"):
                    parent = find(data,job["recheck_of"])
                    if parent and parent.get("status") == "blocked" and (parent.get("hold") or {}).get("last_recheck") != job["id"]:
                        raise ValueError("Record the condition result on the held job with wait --recheck " + job["id"] + ", or reopen it with evidence, before closing this check")
                check_board_completion(job, args.ref)
                handoffs.check_completion(job, data, list(handoffs.records(studio.FILMS)), at)
                do_done(job, args.agent, args.result or "done", at, args.ref)
                board_release(job, args.agent, "review", args.ref)
                close_answered_ask(data, job, args.agent, at)
            elif args.cmd == "block":
                do_block(job, args.agent, args.reason or args.result, at)
                board_release(job, args.agent, "blocked")
            elif args.cmd == "release":
                do_release(job, args.agent, args.note, at)
                board_release(job, args.agent, "doing")
            elif args.cmd == "renew":
                do_renew(job, args.agent, args.eta, at)
                if on_board(job):
                    board_claim(job, args.agent, at)
            elif args.cmd == "progress":
                do_progress(job, args.agent, args.step, args.of, at, args.note, args.films, args.action, args.plan)
                return job, None, touched  # the film's board stage doesn't change
            elif args.cmd == "reopen":
                do_reopen(job, args.agent or "claude", args.note, at)
            elif args.cmd == "wait":
                check = find(data, args.recheck) if args.recheck else None
                if args.recheck and (check or {}).get("recheck_of") != job["id"]:
                    raise ValueError("--recheck must identify this job's verification task")
                verifier = bool(check and check.get("status") == "claimed" and check.get("by") == args.agent)
                set_wait(job, args.agent, at, {"type":args.hold_type,"condition":args.condition,"check_at":args.check_at,"requires":args.requires,
                                                "release":"auto" if args.release_at_time else ""}, args.action, args.recheck, verifier=verifier)
            elif args.cmd == "awaits" and args.clear and not args.dropped and job.get("awaits_ben") and (
                    args.ok or job["status"] in ("open", "claimed", "blocked")):
                # Clearing a held job that goes on = Ben OK'd it (Ben, 25 Oct 14:13): it shows in "Approved, on its
                # way" until it's on YouTube. A job that asked about several cuts needs `approved --entry N`.
                raw = job["awaits_ben"]
                if isinstance(raw, list) and len(raw) > 1:
                    return None, (f"{job['id']} asked Ben about {len(raw)} cuts: use `jobs.py approved {job['id']} --entry N`"
                                  " for the one he OK'd, or --dropped"), touched
                do_approved(job, job, args.agent or "chief", at)
            elif args.cmd == "awaits":
                do_awaits(job, args.agent or "chief", at, what=args.what, file=args.file, version=args.version, due=args.due,
                          airs=args.airs, if_not=args.if_not, card=args.card, title=args.title, number=args.number,
                          vtype=args.vtype, add=args.add, clear=args.clear, prev=args.prev, fixed=args.fixed,
                          destination=args.destination, caption_file=args.caption_file, disclosure_file=args.disclosure_file)
            elif args.cmd == "approved":
                src = find(data, args.from_job) if args.from_job else job
                if not src:
                    return None, f"no {args.from_job}", touched
                do_approved(job, src, args.agent or "chief", at, entry=args.entry, ok_at=args.ok_at, ref=args.ref,
                            over={"what": args.what, "file": args.file, "version": args.version, "airs": args.airs,
                                  "card": args.card, "title": args.title, "number": args.number, "type": args.vtype})
            elif args.cmd == "records-merged":
                check_board_completion(job, args.ref)
                handoffs.check_completion(job, data, list(handoffs.records(studio.FILMS)), at)
                do_records_merged(job, args.agent, args.result, at)
                board_release(job, args.agent, "review", args.ref)
            elif args.cmd == "cancel":
                do_cancel(job, args.agent or "claude", args.note, at)
                reopen_answered_ask(data, job, args.agent or "claude", at)
            elif args.cmd == "handback":
                do_handback(job, args.agent or "relay", args.note, at)
            elif args.cmd == "stuck":
                held = job.get("by") if job["status"] == "claimed" else ""
                do_stuck(job, args.agent or "relay", args.runs, at)
                if held:
                    board_release(job, held, "blocked")
            elif args.cmd == "reroute":
                held = job.get("by") if job["status"] == "claimed" else ""
                do_reroute(job, args.agent or "relay", args.to, args.model, args.note, at,
                           open_claim=bool(getattr(args, "open", False)))
                if held:
                    board_release(job, held, "doing")
            if on_board(job):
                touched += [p for p in [film_status_path(job)] if p]
            return job, None, touched
        except ValueError as e:
            return None, str(e), touched

    if args.git and not (args.cmd == "next" and args.peek):
        who = getattr(args, "agent", "") or getattr(args, "by", "")
        what = " ".join(x for x in ("jobs:", args.cmd, " ".join(getattr(args, "ids", [])) or getattr(args, "id", "") or (args.title if args.cmd == "add" else ""), "by", who) if x)
        job, err = with_git(apply, what)
    else:
        data = load()
        job, err, touched = apply(data)
        if not err and not (args.cmd == "next" and args.peek):
            save(data)
            JOBS_MD.write_text(render(data, at))
            if touched:  # the film's status.json was written by board_claim / board_release
                studio.write_status(studio.FILMS)
    if err:
        print(f"jobs: {err}", file=sys.stderr)
        return 1
    if job and not (args.cmd == "next" and args.peek):
        publish_board()
    if args.cmd == "next" and not job:
        print("jobs: nothing waiting for you")
        return EX_NONE
    if args.cmd == "focus":
        print("focus: " + (", ".join(job["focus"]) or "none"))
        return 0
    if args.cmd == "urgent":
        print("urgent: " + (", ".join(job["urgent"]) or "none"))
        return 0
    print(job.get("result") or "no dependency changes" if args.cmd in ("reconcile","metadata") else show(job) if job else "ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
