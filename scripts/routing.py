#!/usr/bin/env python3
"""Who does what: each kind of job -> the model that does it best, and its backup (Ben, 11 Oct 2026).

Ben, 11 Oct 2026 21:48: "Make sure all the tasks are correctly dedicated to the correct LLM that can do the job. If
GPT-Astra is better at image or graph creation, use GPT-Astra. If Claude Opus 5.5 is better at reasoning and script
writing, use that."

This table is the code copy of AGENTS.md "Who does what"; test_routing.py checks the two agree. Model ids are only the
ones actually configured on the Mac mini on 11 Oct 2026 (Codex models_cache, Claude Code sessions, Cursor cli-config,
the Vertex and ElevenLabs tools). Never add a name that isn't installed.

  python3 scripts/routing.py            # print the table
  python3 scripts/routing.py chart      # one kind: primary, backup, model to pass

Fallback chains (Ben, 11 Oct 2026 23:40 and 23:47): "if Claude Code is out of usage you can use a Claude model in
Cursor" and "remember we also have Gemini and Codex". Each kind has a CHAIN: the primary, then every stand-in in
order. A Claude-owned job goes 1) Claude Code, 2) Cursor CLI on the same Claude model (CURSOR_CLAUDE_MODEL), 3) Gemini
via `agy` for reasoning, scripts, listings and review notes, 4) Codex gpt-6-astra as the last resort. Code and
graphics go to Codex first. When a worker is out of usage or rate-limited, chief_relay.py walks the chain to the next
worker that is up (`jobs.py reroute` for a job already addressed to the worker that ran out), instead of parking the
job; the next job of that kind goes back to the primary once it's up again. Which worker ran each job is logged
(~/_desk/state/chief/runs.jsonl).
An ordinary worker never makes a protected call (PROTECTED); the elected acting Chief holds the role. Workers park it with
`jobs.py block --reason "parked for Chief: ..."`.
"""
from __future__ import annotations

import os
import hashlib
import json
import pathlib
import datetime as dt
import re
import shutil
import sys

# Real, configured model ids (11 Oct 2026).
MODELS = {
    "grok": "Grok Bot app (Chief)",
    "claude-opus-5-5": "Claude Opus 5.5 (Claude cloud sessions; Claude Code 2.1.288 on the Mini)",
    "gpt-6-astra": "GPT-6-Astra (Codex CLI 0.160, `-m gpt-6-astra`; checked on the Mini 11 Oct)",
    "gpt-6.1-sol": "GPT-6.1-Sol (Codex CLI default)",
    "gpt-6.3-astra": "GPT-6.3-Astra (Mini CLI 0.177.4 model/list, J5801, 14 Dec 2026; catalog only)",
    "cursor-auto": "Cursor agent CLI, model Auto",
    "cursor-grok-4-7": "Grok 4.7 inside the Cursor agent CLI (`agent --model grok-4.7`; Ben, 15 Oct 2026: plenty of "
                       "usage left). Cursor's own default for code, assembly and Studio work",
    "gemini-argon": "Gemini hard lane via Antigravity `agy` (routing key `gemini-argon`; switched 20 Nov 2026 in J3218 "
                    "to Gemini 4 Neon High `gemini-4-neon-high` with `gemini-helium-high` as documented fallback): "
                    "Gemini's lane for reasoning, review, QA, listings and claim checks",
    "cursor-claude-opus-5-5": "Claude Opus 5.5 inside the Cursor agent CLI on the Mini (`agent --model claude-opus-5-5`); "
                              "Claude's first fallback when Claude Code is out of usage",
    "gemini-agy": "Gemini via Antigravity `agy` on Gemini 4 Neon High, the same model as gemini-argon (Ben, 21 Nov 2026)",
    "mini-claude-opus-5-5": "Claude Code CLI on the Mac mini, woken by the relay as worker `claudecode` (Ben's Max 20x "
                            "plan, 9 Nov 2026: Codex and Cursor out of credit, Claude has the biggest pool)",
    "eleven_v3": "ElevenLabs eleven_v3, voice Ben Orbit Narrator (API only)",
    "scribe_v2": "ElevenLabs Scribe v2 (VO word check)",
    "veo-3.1-fast-generate-001": "Vertex Veo 3.1 Fast",
    "veo-3.1-generate-001": "Vertex Veo 3.1 Quality",
    "gemini-omni-flash-preview": "Vertex Gemini Omni Flash, location global (Orbit only)",
    "gemini-2.5-flash-image": "Vertex Gemini 2.5 Flash Image (stills, no text)",
    "flow-veo-3.1": "Google Flow Veo 3.1 (Mini browser)",
    "flow-nano-banana-2": "Google Flow Nano Banana 2 (stills)",
}

# The agent (jobs.py --agent) that runs each model. "gemini" = the Antigravity `agy` CLI woken by the relay itself.
RUNS_ON = {"grok": "chief", "claude-opus-5-5": "claude", "gpt-6-astra": "codex", "gpt-6.1-sol": "codex",
           "gpt-6.3-astra": "codex",
           "cursor-auto": "cursor", "cursor-claude-opus-5-5": "cursor", "cursor-grok-4-7": "cursor",
           "gemini-agy": "gemini", "gemini-argon": "gemini", "mini-claude-opus-5-5": "claudecode"}

# The Mini workers the relay can wake (chief_relay.cli_spec). Claude (the cloud Chief) and Chief are woken elsewhere.
# `claudecode` is Claude Code run as an ordinary worker on the Mini (Ben, 9 Nov 2026), a different id from the cloud
# `claude` so the Chief election and its stall marks never block or borrow it.
MINI_WORKERS = ("cursor", "codex", "gemini", "claudecode")

# The model id the Cursor agent CLI is given (`agent --model <id>`) when it stands in for Claude. "claude-opus-5-5" is
# the Opus 5.5 entry in Cursor's own model list on the Mini (availableDefaultModels2: name "claude-opus-5-5",
# supportsAgent true; read 11 Oct 2026). It is the same Opus tier Claude Code runs. Cursor also lists
# claude-fable-5-1 (special data-retention terms), which we don't use. If Cursor renames the id, change it here or set
# CURSOR_CLAUDE_MODEL in the relay's environment; `agent --list-models` on the Mini shows the current names.
CURSOR_CLAUDE_MODEL = os.environ.get("CURSOR_CLAUDE_MODEL", "claude-opus-5-5")

# routing key -> the string the worker's CLI takes. "" = the CLI's own default (Cursor Auto, agy's default Gemini).
# Ben, 15 Oct 2026: "choose the best fit model for the job ... Cursor doesn't always have to be on Auto, it could be
# on Grok 4.7 ... Gemini could use Gemini Argon if it's a really complex task". The CLI ids can be overridden from the
# relay's environment if the Mini's lists name them differently (`agent --list-models`, `agy` model list); a run that
# fails on an unknown model flags that model and the job walks on, so a wrong id never stops the queue.
# Read on the Mini 15 Oct 2026 (J0270, 05_Analytics/ai_spend/MODELS_2026-10-15.md): `agent` takes the bare "grok-4.7"
# (its list shows only grok-4.7-low…xhigh, but the bare id ran); `agy` has no "gemini-argon" (it exits "not recognized")
# Argon has since been removed; Neon High remains the hard-lane default (J7184).
# Updated 20 Nov 2026 (J3218, 05_Analytics/ai_spend/MODELS_2026-11-20.md): Gemini 4 Neon (High) passed reply,
# audio_input (0.99-1.00) and moving_video_input (3/3, left_to_right + right_to_left) on agy 1.5.13. Routing key stays
# "gemini-argon" so CHAINS and tests don't change. Documented fallback if Neon errors or hits quota: set
# AGY_ARGON_MODEL=gemini-helium-high (AGY_ARGON_FALLBACK).
# 21 Nov 2026 (Ben, in chat: "Sure" to Neon on every Gemini lane): `gemini-agy` (charts, thumbnails, assembly and the facts
# first lane) uses Neon High too; J7184 adds a bounded routine-only Helium trial below.
CURSOR_GROK_MODEL = os.environ.get("CURSOR_GROK_MODEL", "grok-4.7")
AGY_ARGON_FALLBACK = "gemini-helium-high"
AGY_ARGON_MODEL = os.environ.get("AGY_ARGON_MODEL", "gemini-4-neon-high")
CLI_MODEL = {"cursor-auto": "", "cursor-claude-opus-5-5": CURSOR_CLAUDE_MODEL, "cursor-grok-4-7": CURSOR_GROK_MODEL,
             "gemini-agy": AGY_ARGON_MODEL, "gemini-argon": AGY_ARGON_MODEL, "mini-claude-opus-5-5": ""}

# J7184: one switch, automatically ends after 10 January (UTC).
HELIUM_TRIAL_ENABLED = True
HELIUM_TRIAL_END = dt.date(2027, 1, 10)
MODELS["gemini-helium-high"] = "Helium High: bounded routine read-only trial"
RUNS_ON["gemini-helium-high"] = "gemini"
CLI_MODEL["gemini-helium-high"] = "gemini-helium-high"


# Scope is an explicit reviewer attestation, bound to the task text. Titles never enrol jobs.
# This digest detects stale scope after edits; it is not an authentication boundary.
HELIUM_SCOPE_FIELDS = ("id", "title", "body", "kind", "film", "films", "stage",
                       "remaining_action", "required_capabilities", "recheck_of", "review_of", "needs", "ref")
HELIUM_EXCLUDED = re.compile(
    r"audio|moving_video|voice|listen|spoken|narration|film|YouTube|Studio|upload|publish|"
    r"schedule|retitle|privacy|live video|caption|thumbnail|facts?|claims?|sources?|script|QA|spend|"
    r"\bVO\b|video|mp4|wav|mp3|merge|delete|buffer|description|tags|pinned comment|deploy", re.I)


def helium_scope_digest(job: dict) -> str:
    values = {k: job.get(k) for k in HELIUM_SCOPE_FIELDS}
    hold = job.get("hold") or {}
    values["hold"] = {k: hold.get(k) for k in ("type", "condition", "requires")}
    return hashlib.sha256(json.dumps(values, sort_keys=True).encode()).hexdigest()


def verified_helium_scope(job: dict) -> bool:
    scope = job.get("helium_scope")
    return (isinstance(scope, dict) and scope.get("version") == 1
            and scope.get("operation") == "records_read_only"
            and scope.get("verified_by") in {"claude", "codex", "gemini", "chief"}
            and scope.get("task_sha256") == helium_scope_digest(job))


def helium_excluded(job: dict, *, generated_body=False) -> bool:
    # J7200: kind "review" qualifies only as an exact generated condition verifier.
    if job.get("kind") != ("review" if job.get("recheck_of") else "assembly"):
        return True
    if any(job.get(k) for k in ("film", "films", "stage", "required_capabilities", "review_of")):
        return True
    fields = ("title", "remaining_action", "ref") if generated_body else ("title", "body", "remaining_action", "ref")
    hold = job.get("hold") or {}
    text = " ".join(str(job.get(k) or "") for k in fields) + " " + str(hold.get("condition") or "")
    return bool(hold.get("requires") or HELIUM_EXCLUDED.search(text))


def condition_verification_body(parent: dict) -> str:
    condition = (parent.get("hold") or {}).get("condition") or "Required predecessor is complete; verify remaining gates and approvals"
    return ("Verify the waiting condition for " + parent["id"] + ": " + condition +
            ". Read the original job, latest result, evidence and approval history. This is a verification task, not permission to upload, spend or change a schedule. "
            "If the condition is proven satisfied, and all original gates/Ben approvals remain valid, reopen the original job with an evidence note. "
            "Otherwise keep it blocked and run jobs.py wait " + parent["id"] + " --agent <your agent id> --condition '<actual unmet condition>' --check-at '<next sensible UTC time>' --type input --recheck RECHECK_ID. "
            "Use this task's actual id for RECHECK_ID. Then finish this verification task. Never infer test completion, public status or restored credits from a date alone. "
            "If you cannot verify, record why and follow the original recorded retry date, or retry in six hours when none is specified. Update --action with the actual unfinished action if needed.")


def routine_helium_job(job: dict, today=None, parents=None) -> bool:
    """Only attested read-only records and their exact generated verifiers qualify.

    Verifiers re-read the current parent, so a copied or stale parent attestation
    cannot conceal a hard-lane task. Missing/unreadable scope stays on Neon.
    """
    if not HELIUM_TRIAL_ENABLED or (today or dt.datetime.now(dt.timezone.utc).date()) > HELIUM_TRIAL_END:
        return False
    parent_id = job.get("recheck_of")
    if not parent_id:
        return verified_helium_scope(job) and not helium_excluded(job)
    if (job.get("kind") != "review" or job.get("title") != "Verify condition for " + str(parent_id)
            or helium_excluded(job, generated_body=True)):
        return False
    if not isinstance(job.get("helium_parent_scope"), dict):  # J7200: no 18 MB queue read for ordinary verifiers
        return False
    if parents is None:
        try:
            rows = json.loads((pathlib.Path(__file__).resolve().parents[1] / "jobs/queue.json").read_text())["jobs"]
            parents = {j["id"]: j for j in rows}
        except (OSError, ValueError, KeyError, TypeError):
            return False
    parent = parents.get(parent_id)
    if not isinstance(parent, dict) or parent.get("recheck_of") or parent.get("status") != "blocked":
        return False
    hold = parent.get("hold") or {}
    return (hold.get("type") in {"input", "dependency"}
            and routine_helium_job(parent, today, parents)
            and job.get("helium_parent_scope") == parent.get("helium_scope")
            and verified_helium_scope(parent)
            and job.get("body") == condition_verification_body(parent))


def rejected_helium_stripped(job: dict) -> str:
    """The job's own `model`, or "" when it is a Helium override the trial rejects (J7200: no dispatch path may
    observe a rejected gemini-helium-high, so job_chain/next_lane/lane_fits/preferred_worker all read it here)."""
    m = job.get("model") or ""
    return "" if m == "gemini-helium-high" and not routine_helium_job(job) else m


# Claude's first fallback when Claude Code is out of usage or rate-limited (Ben, 11 Oct 2026 23:40).
CLAUDE_FALLBACK = ("cursor", "cursor-claude-opus-5-5")
GEMINI = ("gemini", "gemini-agy")
ARGON = ("gemini", "gemini-argon")
ASTRA = ("codex", "gpt-6-astra")
SOL = ("codex", "gpt-6.1-sol")
CURSOR_GROK = ("cursor", "cursor-grok-4-7")
CURSOR_AUTO = ("cursor", "cursor-auto")
MINI_CLAUDE = ("claudecode", "mini-claude-opus-5-5")

# Calls only Chief (Grok) makes; real money and the irreversible stay with Ben.
PROTECTED = ("final OK / PASS", "merge", "AGENTS.md and the Never list", "spend past the written rules",
             "anything irreversible")

# Ben, 24 Nov 2026, in chat: "Cursor and Grokbot are tied up in the X subscription ... I've dropped it down to £20 a
# month ... they're going to be used up pretty quickly ... Gemini, we have a lot of usage ... Claude, we have a lot of
# usage ... Codex, we're on the £90 a month plan, so we have a decent amount". So Cursor and Grok Bot are the last
# resort in every chain. Judgment work (scripts, reviews, QA, listings) goes Claude -> Claude Code on the Mini (the
# same Opus, Ben's big Claude plan) -> Gemini Argon -> Codex, and only then Cursor on Claude. Code and graphics stay
# Codex first, Studio browser work goes to Gemini first, and the paid tool runs (voice, pictures, video) to Codex,
# then Gemini, then Claude Code.
_CLAUDE_CHAIN = [("claude", "claude-opus-5-5"), MINI_CLAUDE, ARGON, ASTRA, CLAUDE_FALLBACK]

# kind: (job type, chain [(agent, model), ...] primary first, how the job runs). Code and graphics: Codex first.
# Tool jobs (vo, image, video): the same tool, run by whichever worker is up.
CHAINS = {
    "script":   ("Script writing and fact research", _CLAUDE_CHAIN,
                 "Claude writes; Gemini (agy) drafts SOURCES.md and checks every claim (kind facts). A Gemini or Codex "
                 "draft is a draft only; Claude or Chief locks it"),
    "facts":    ("Sources and claims check", [ARGON, ("claude", "claude-opus-5-5"), MINI_CLAUDE, ASTRA,
                                               ("cursor", "gemini-agy"), CLAUDE_FALLBACK],
                 "the worker runs `agy` (claims as <driver>/gemini), or the relay wakes agy itself; Claude's quote "
                 "check backs it"),
    "review":   ("Script review, reasoning, shot lists, music prompts", _CLAUDE_CHAIN,
                 "a stand-in's review is advisory; Chief makes the call"),
    "vo":       ("Voice-over", [("codex", "eleven_v3"), ("gemini", "eleven_v3"), ("claudecode", "eleven_v3"),
                                ("cursor", "eleven_v3")],
                 "vo_take.py / el_client.py on the Mini, Scribe v2 check; no other voice, ever"),
    "image":    ("Stills, plates and thumbnail art", [("codex", "gemini-2.5-flash-image"),
                                                      ("gemini", "gemini-2.5-flash-image"),
                                                      ("claudecode", "gemini-2.5-flash-image"),
                                                      ("cursor", "gemini-2.5-flash-image")],
                 "Master frame or NASA plate first, else Flow Nano Banana 2 (every channel, Ben 5 Nov 2026), then Vertex. "
                 "Text always from the builders, never the image model"),
    "chart":    ("Charts, graphs, overlays, people cards, date call-outs, thumbnail builders",
                 [ASTRA, GEMINI, MINI_CLAUDE, CURSOR_GROK, CURSOR_AUTO],
                 "our own code graphics (Python/ffmpeg), rendered per row"),
    "thumb":    ("Thumbnail design: the whole thumbnail (art, character, hook text) and its Test & Compare variants",
                 [ASTRA, GEMINI, MINI_CLAUDE, CURSOR_GROK, CURSOR_AUTO],
                 "Codex designs it (Ben, 14 Oct 2026: Codex built NO WAY OUT? / NO SOLID GROUND?, which beat the house "
                 "style on sight); every new design goes in as Test & Compare B against the live thumb and the result "
                 "decides; checks: 1280x720, under 2 MB, readable at 168 px, nothing under the duration badge"),
    "video":    ("Video generation", [("codex", "veo-3.1-fast-generate-001"), ("gemini", "veo-3.1-fast-generate-001"),
                                      ("claudecode", "veo-3.1-fast-generate-001"),
                                      ("cursor", "veo-3.1-fast-generate-001")],
                 "Flow Veo 3.1 first for both channels (Ben, 5 Nov 2026: Flow has lots of credit), then Vertex Veo (Quality "
                 "only for a hero); Omni gemini-omni-flash-preview at global for Orbit only when a job names it"),
    "assembly": ("Picture assembly, ffmpeg, code and tools", [SOL, MINI_CLAUDE, GEMINI, CURSOR_GROK, CURSOR_AUTO],
                 "on the Mini; long renders in detached tmux"),
    "qa":       ("Frame review and QA", _CLAUDE_CHAIN,
                 "picture_qa / polish_gate / music_gate must PASS first; Chief gives the PASS"),
    "listing":  ("Titles, descriptions, tags, SEO", _CLAUDE_CHAIN,
                 "Gemini checks any fact in it; Chief OKs; applied by the upload or Studio job"),
    "studio":   ("Studio browser tasks", [ARGON, SOL, MINI_CLAUDE, ("chief", "grok"), CURSOR_GROK, CURSOR_AUTO],
                 "each channel's Studio browser on its own CDP port (its channel file); never Replace, never delete"),
    "chief":    ("Merges, final OK, PASS, AGENTS.md", [("claude", "claude-opus-5-5"), ASTRA, ARGON, ("chief", "grok")],
                 "only the elected Chief may claim; Claude -> Codex -> Gemini -> Grok (Ben, 24 Nov 2026: Grok Bot is on a £20 plan); money and the irreversible stay with Ben"),
}

# Older view kept for callers: kind -> (job type, primary, first fallback or None, how).
KINDS = {k: (what, ch[0], ch[1] if len(ch) > 1 else None, how) for k, (what, ch, how) in CHAINS.items()}

# ---- Out of credit, per model (Ben, 14 Oct 2026: "Once Cursor and also Grokbot have run out of credits, please add a
# flag onto the system ... and switch it then to Codex or to Cursor or to Gemini to run. We need this system up 24/7").
# A flag names a model (one lane) or an agent (all its lanes). Two sources:
#   - scripts/credit_flags.json, committed: Claude or Chief set it from the credit readings (ai_spend.py) with the
#     known reset time, e.g. Cursor's "Other Models" pool (Claude-in-Cursor) used up until 6 Nov while its own
#     models (Auto) still have credit;
#   - the relay's own marks (chief_relay.py): a run that ends out of credit on a model with its own pool flags that
#     model only, so Cursor on Auto keeps working while Claude-in-Cursor waits.
# The chains skip flagged lanes, so a job goes straight to the next worker and model that can run it.
# Models that bill a pool of their own, separate from the worker's other models (an out-of-credit run on one of these
# flags the model, not the whole worker).
SEPARATE_POOLS = {"cursor-claude-opus-5-5"}
OUT = set()   # flagged model ids and agent ids; chief_relay.py fills it each run (credit_flags.json + its own marks)
FLAGS_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "credit_flags.json")


def find_cli(env: str, name: str, home) -> str | None:
    """Where a worker's CLI is on this machine (the relay and the MacBook worker both ask; one copy since J2463).
    An explicit override (CODEX_BIN, AGY_BIN, CLAUDE_BIN, ...) is the answer: when that file is missing or not
    runnable the CLI counts as missing, and the usual install places are not searched (J2235 F-01a: a test that
    pointed CODEX_BIN at a missing file still found a real codex in /opt/homebrew/bin). Without an override:
    PATH, then the places launchd's `zsh -lc` leaves off PATH (npm-global, ~/.local, Homebrew)."""
    given = os.environ.get(env)
    if given:
        return given if os.access(given, os.X_OK) else None
    cands = [shutil.which(name)] + [os.path.join(str(home), d, name) for d in (".npm-global/bin", ".local/bin")] \
        + [f"/opt/homebrew/bin/{name}", f"/usr/local/bin/{name}"]
    return next((c for c in cands if c and os.access(c, os.X_OK)), None)


def read_flags(now=None, path: str = FLAGS_FILE) -> dict:
    """{model or agent: reason} for flags in credit_flags.json still in force (out_until in the future, ISO UTC)."""
    import datetime as dt
    import json
    now = now or dt.datetime.now(dt.timezone.utc)
    try:
        with open(path) as f:
            flags = json.load(f).get("flags", {})
    except (OSError, ValueError, AttributeError):
        return {}
    out = {}
    for k, v in flags.items():
        try:
            until = dt.datetime.fromisoformat(str(v.get("out_until", "")).replace("Z", "+00:00"))
        except ValueError:
            continue
        if until.tzinfo is None:
            until = until.replace(tzinfo=dt.timezone.utc)
        if until > now:
            out[k] = f"{v.get('reason') or 'out of credit'} (until {v['out_until']})"
    return out


def lane_ok(agent: str, model: str) -> bool:
    """A lane can run unless its model or its whole agent is flagged out of credit."""
    return model not in OUT and agent not in OUT


def claude_flagged() -> bool:
    """Claude (and therefore Claude Code on the Mini) is flagged out of credit."""
    if "claude" in OUT or "claudecode" in OUT or "mini-claude-opus-5-5" in OUT:
        return True
    flags = read_flags()
    return any(k in flags for k in ("claude", "claudecode", "mini-claude-opus-5-5"))


def lane_fits(job: dict, agent: str) -> bool:
    """True when `agent` has a live lane on this job's chain.

    No chain means the job was never pinned to one (any worker, as before). Claude Code on the
    Mini fits only while Claude itself is not flagged out."""
    if agent == "claudecode" and claude_flagged():
        return False
    ch = job_chain(job)
    if not ch:
        return True
    return any(a == agent and lane_ok(a, m) for a, m in ch)


def chain(kind: str) -> list:
    """Primary, then every fallback in order."""
    return list(CHAINS[kind][1])


def fallbacks(kind: str) -> list:
    """The kind's stand-ins in order (the chain without its primary)."""
    return chain(kind)[1:]


lanes = chain  # older name


# Flow names for the Vertex picture models (used by every channel whose picture_route starts with Flow).
FLOW_NAMES = {"veo-3.1-fast-generate-001": "flow-veo-3.1", "veo-3.1-generate-001": "flow-veo-3.1",
            "gemini-2.5-flash-image": "flow-nano-banana-2"}


def _picture_route(job: dict) -> str:
    """The job's channel's picture_route (channels/<slug>/channel.json): flow_only or flow_first (the default)."""
    try:
        import channels
        repo = job.get("repo") if job.get("repo") in channels.slugs() else channels.default()
        return channels.get(repo).get("picture_route") or "flow_first"
    except Exception:  # noqa: BLE001  (a missing channel file never stops routing)
        # Not knowing the channel's route, take the one that cannot bill: Flow on the paid-for credits, no priced Vertex.
        return "flow_only"


def job_chain(job: dict) -> list:
    """The chain for one job: its kind's chain; a job naming only a model gets the chain of the first kind whose
    primary runs that model (claude-opus-5-5 -> the Claude chain), else just that model."""
    kind = job.get("kind")
    if kind in CHAINS:
        ch = chain(kind)
        route = _picture_route(job) if kind in ("video", "image") else ""
        if route == "flow_only":
            # e.g. HOS: picture is minted in Flow on the Ultra credits; Vertex is a separate, priced route (Claude as
            # acting Chief, 14 Oct 2026: J0140 was walked to "Gemini on veo-3.1-fast-generate-001", which reads as Vertex).
            ch = [(a, FLOW_NAMES.get(m, m)) for a, m in ch]
        elif route:
            # OWB too goes to Flow first (Ben, 5 Nov 2026: "For the image generation block we have Gemini flow lots of
            # credit"): the AI Ultra credits are already paid for, Vertex bills GBP. Vertex stays behind it as the
            # fallback, still inside the written spend rules.
            ch = [(a, FLOW_NAMES.get(m, m)) for a, m in ch] + ch
        return ch
    m = rejected_helium_stripped(job)
    for k, (_, ch, _) in CHAINS.items():
        if ch[0][1] == m:
            return list(ch)
    return [(RUNS_ON[m], m)] if m in RUNS_ON else []


def next_lane(job: dict, after_agent: str = "", up=None, after_model: str = ""):
    """The first lane in the job's chain after the lane (after_agent, after_model) whose worker is a Mini worker in
    `up`. With no `after_agent`, the first such lane from the top. None when the chain runs out."""
    ch = job_chain(job)
    start = 0
    if after_agent:
        idx = [i for i, (a, m) in enumerate(ch) if a == after_agent and (not after_model or m == after_model)]
        start = idx[0] + 1 if idx else 0
    for a, m in ch[start:]:
        if a in MINI_WORKERS and (up is None or a in up) and lane_ok(a, m):
            return (a, m)
    return None


def claude_owned(job: dict) -> bool:
    """Claude does this job first: its model is claude-opus-5-5, or (no model named) its kind's primary is Claude."""
    m = job.get("model") or ""
    if m:
        return RUNS_ON.get(m) == "claude"
    kind = job.get("kind")
    return kind in CHAINS and CHAINS[kind][1][0][0] == "claude"


def cli_model(key: str) -> str:
    """The id the worker's CLI is given for a routing key: Codex takes the key itself (gpt-...), Cursor takes
    CLI_MODEL's string ("" = its Auto default)."""
    if key in CLI_MODEL:
        return CLI_MODEL[key]
    return key


def route(kind: str) -> dict:
    if kind not in KINDS:
        raise ValueError(f"kind must be one of {', '.join(KINDS)}")
    what, primary, backup, how = KINDS[kind]
    fb = fallbacks(kind)
    return {"kind": kind, "what": what, "primary": primary, "backup": fb[0] if fb else None, "fallbacks": fb,
            "how": how}


def model_for(job: dict, agent: str) -> str:
    """The model `agent` should run for this job: the job's own `model` if it names one this agent runs, else the
    table's model for this agent in the job's kind (primary, then fallbacks in order), else "" (the agent's default).
    A Claude job handed to Cursor gets cursor-claude-opus-5-5, so Cursor runs it on the Claude model, not Auto."""
    if agent == "gemini" and routine_helium_job(job) and lane_ok(agent, "gemini-helium-high"):
        return "gemini-helium-high"
    m = job.get("model") or ""
    if m == "gemini-helium-high" and not routine_helium_job(job):
        m = ""
        job = dict(job, model="")  # job_chain must not reintroduce the rejected override
    if m and RUNS_ON.get(m) == agent and lane_ok(agent, m):
        return m
    for a, lm in job_chain(job):
        if a == agent and lane_ok(a, lm):  # this agent's first lane with credit decides (facts: Cursor drives agy)
            return lm if RUNS_ON.get(lm) == agent else ""
    return ""


def preferred_worker(job: dict, up=None) -> str:
    """The Mini worker a job should go to: its own model's worker, else the first Mini worker in its chain that is in
    `up` (all of them when up is None); "" when the chain names none (any worker will do)."""
    m = rejected_helium_stripped(job)
    if RUNS_ON.get(m) in MINI_WORKERS and (up is None or RUNS_ON[m] in up) and lane_ok(RUNS_ON[m], m):
        return RUNS_ON[m]
    lane = next_lane(job, up=up)
    return lane[0] if lane else ""


def table() -> str:
    rows = ["| Job type | kind | Primary | Fallbacks, in order |", "|---|---|---|---|"]
    for k, (what, p, _, _) in KINDS.items():  # noqa: B007
        fb = fallbacks(k)
        rows.append(f"| {what} | `{k}` | {p[0]} · `{p[1]}` | "
                    + (" → ".join(f"{a} · `{m}`" for a, m in fb) if fb else "none: parked for Chief") + " |")
    return "\n".join(rows)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        r = route(sys.argv[1])
        print(f"{r['what']}\n  primary: {r['primary'][0]} ({MODELS[r['primary'][1]]})\n"
              + ("".join(f"  fallback {i}: {a} ({MODELS[m]})\n" for i, (a, m) in enumerate(r["fallbacks"], 1))
                 or "  fallback: none (parked for Chief)\n")
              + f"  how:     {r['how']}")
    else:
        print(table())
