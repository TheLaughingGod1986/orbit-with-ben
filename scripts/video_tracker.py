#!/usr/bin/env python3
"""Per-video Studio tracker (Ben, 24 Oct 2026): one card per long/Short.

Internal lane ids (payload): upcoming → progress → changes → ready → approved → done.
The Videos tab UI remaps these to nine swim lanes (Ben, 7 Nov 2026):
  Backlog → To do → In progress → QA → UAT → Passed → Scheduled → Live → Post-live
  (`board_site/studio_app.js` `videoLane`). Ben only acts in UAT; Approve → Passed (ready to
  schedule); notes/fixes → In progress. "approved" here is Passed on the board.

Derived from jobs/queue.json, UPLOADS.json / PACKAGE_UPLOAD_RESULT, film_briefs, HOS PIPELINE,
OWB status.json, and Ben's board checks (`[Ben] OK/changes` via /api/checks). Optional overrides
in 05_Analytics/kanban/video_overrides.json.

Planned Shorts (Ben, 7 Nov 2026; undated Orbit, 7 Nov 2026): upcoming longs with no uploaded
Shorts yet get board-only Short cards on Videos → Backlog (HOS 4, Orbit 2 per cadence). An air
date is copied when the parent has one; undated Orbit backlog longs still get the pair with no
invented date. Keys use `:S:planned-N` — never a YouTube id — and never start production, WIP,
uploads or jobs. Parents that already have uploaded/live Shorts do not get extra placeholders.
"""
from __future__ import annotations

import queue_store

from board_site import read_url, site_url

import json
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

from video_progress import job_targets
import channels
import channel_films
import listing_package as lp

ROOT = Path(__file__).resolve().parents[1]
OVERRIDES = channels.studio_records("kanban", "video_overrides.json")
PUBLIC_DATA = channels.studio_records("dashboard", "data.json")  # Channel Tracker: real public YouTube videos
LONDON = ZoneInfo("Europe/London")

LANES = ("upcoming", "progress", "changes", "ready", "approved", "done")
LANE_LABELS = {
    "upcoming": "Upcoming",
    "progress": "In progress",
    "changes": "Changes requested",
    "ready": "Ready for OK",
    "approved": "Approved, on its way",
    "done": "On YouTube",
}
LIVE_STATUSES = frozenset({"open", "claimed", "blocked"})
DONE_PUBLIC_DAYS = 14
# Planned Shorts on Videos → Backlog for upcoming longs with no uploads yet (Ben, 7 Nov 2026 cadence). How many per
# long is each channel's own setting (`shorts.planned_per_long` in its studio/channel.json). Never invent YouTube ids
# or air dates — undated parents keep empty air on their planned Shorts.
PLANNED_SHORT_TOKEN = "planned"

BEN_CHANGES_RE = re.compile(
    r"Ben'?s?\s+(\d+)\s+changes|\bchanges?\s+on\s+master\b|\bchange tick\b",
    re.I,
)
NOTE_LINE_RE = re.compile(
    r"(?:^|\n)\s*(?:\(?\d+\)|[•\-*]|\d+\.)\s*(?:(?P<t>\d{1,2}:\d{2})\s*[:\-]?\s*)?(?P<text>.+)",
)


def _parse_iso(s: str | None) -> datetime | None:
    if not s:
        return None
    try:
        return datetime.fromisoformat(str(s).replace("Z", "+00:00")).astimezone(timezone.utc)
    except (ValueError, TypeError):
        return None


def _labels_re() -> str:
    """Every channel's label as a regex alternation, for text that starts with one."""
    return "|".join(re.escape(label) for label in channels.labels())


def check_id(key: str) -> str:
    """OWB:028 → OWB-028 (board checks store)."""
    return key.replace(":", "-")


def load_overrides(path: Path | None = None) -> dict:
    p = path or OVERRIDES
    if not p.exists():
        return {}
    try:
        doc = json.loads(p.read_text())
    except (OSError, ValueError):
        return {}
    return doc if isinstance(doc, dict) else {}


def parse_change_notes(text: str) -> list[dict]:
    """Pull timecoded fix lines from a Ben changes post or job body."""
    out, seen = [], set()
    for m in NOTE_LINE_RE.finditer(text or ""):
        t = (m.group("t") or "").strip()
        body = (m.group("text") or "").strip()
        body = re.sub(r"\s+", " ", body)
        if len(body) < 8:
            continue
        if re.match(rf"^(Chief ruling|URGENT|{_labels_re()}|Studio Kanban|After |Follow )\b", body, re.I):
            continue
        key = (t, body[:80].lower())
        if key in seen:
            continue
        seen.add(key)
        out.append({"t": t, "text": body[:200], "done": False})
    return out


def past_notes(*checks_and_versions) -> list[dict]:
    """Ben's earlier change requests to show under a re-sent cut (Ben, 8 Nov 2026: "when the fixes are in place and it's
    UAT again, can we get a list of the problems below"). Each arg is (check doc, current version); a change tick on an
    older version than the cut now on show counts. [{version, at, notes: [{t, text}]}], oldest first, no repeats."""
    out, seen = [], set()
    for doc, current in checks_and_versions:
        if not doc or doc.get("verdict") != "change":
            continue
        old = str(doc.get("version") or "")
        if current and old and old == str(current):
            continue  # the change request is on this very cut: it's still being fixed, not a past problem
        notes = [{"t": n["t"], "text": n["text"]} for n in notes_from_check(doc)]
        key = (old, doc.get("at"))
        if notes and key not in seen:
            seen.add(key)
            out.append({"version": old, "at": str(doc.get("at") or ""), "notes": notes})
    return sorted(out, key=lambda x: x["at"])


def notes_from_check(doc: dict | None) -> list[dict]:
    if not doc or doc.get("verdict") != "change":
        return []
    fixes = doc.get("fixes") or []
    notes = []
    for f in fixes:
        if not isinstance(f, dict):
            continue
        text = str(f.get("text") or "").strip()
        if not text:
            continue
        notes.append({"t": str(f.get("t") or "").strip(), "text": text[:200], "done": False})
    if notes:
        return notes
    return parse_change_notes(str(doc.get("note") or ""))


def notes_from_job(job: dict) -> list[dict]:
    blob = (job.get("title") or "") + "\n" + (job.get("body") or "")
    if not BEN_CHANGES_RE.search(blob):
        return []
    return parse_change_notes(job.get("body") or "") or parse_change_notes(job.get("title") or "")


def is_ben_changes_job(job: dict) -> bool:
    blob = (job.get("title") or "") + "\n" + (job.get("body") or "")
    return bool(BEN_CHANGES_RE.search(blob))


def london_slot(iso: str | None) -> str:
    dt = _parse_iso(iso)
    if not dt:
        return ""
    local = dt.astimezone(LONDON)
    # %-d is libc-only; strip a leading zero instead for portability.
    return local.strftime("%a %d %b %Y %H:%M %Z").replace(" 0", " ").replace("UTC", "GMT")


def youtube_state(release: dict | None, upload_meta: dict | None) -> dict | None:
    """Normalize to {state, videoId, publishAt, url, privacy}."""
    if release and release.get("videoId"):
        publish_at = release.get("publishAt") or ""
        state = release.get("state") or "uploaded"
        privacy = "public" if state == "live" else "private" if state in ("scheduled", "uploaded") else state
        return {
            "state": state,
            "videoId": release["videoId"],
            "publishAt": publish_at,
            "privacy": privacy,
            "url": f"https://youtu.be/{release['videoId']}",
            "publishAtLondon": london_slot(publish_at),
        }
    if upload_meta and upload_meta.get("videoId"):
        vid = upload_meta["videoId"]
        publish_at = upload_meta.get("publishAt") or ""
        privacy = upload_meta.get("privacyStatus") or upload_meta.get("privacy") or "private"
        if privacy == "public":
            state = "live"
        elif publish_at:
            state = "scheduled"
        else:
            state = "uploaded"
        return {
            "state": state,
            "videoId": vid,
            "publishAt": publish_at,
            "privacy": privacy,
            "url": f"https://youtu.be/{vid}",
            "publishAtLondon": london_slot(publish_at),
        }
    return None


def _receipt_privacy(root: Path, package_dir: str, video_id: str = "") -> tuple[str, str]:
    """Best privacy/publishAt from the newest PACKAGE_UPLOAD_RESULT in a package dir (only receipts for `video_id`
    when given: one folder can hold the receipts of an old copy and its swap)."""
    if not package_dir:
        return "", ""
    folder = root / package_dir
    if not folder.is_dir():
        return "", ""
    best = ("", "")
    for path in sorted(folder.glob("PACKAGE_UPLOAD_RESULT*.json")):
        try:
            doc = json.loads(path.read_text())
            upload = doc.get("upload") or {}
            if doc.get("ok") is not True or doc.get("dryRun") is not False:
                continue
            response = upload.get("responseSummary") or {}
            if isinstance(response, str):
                try:
                    response = json.loads(response)
                except ValueError:
                    response = {}
            rid = response.get("id") or upload.get("platformPostId") or ""
            if video_id and rid and rid != video_id:
                continue
            privacy = response.get("privacyStatus") or ""
            publish_at = upload.get("scheduledFor") or response.get("publishAt") or ""
            if privacy or publish_at:
                best = (privacy, publish_at)
        except (OSError, ValueError, TypeError):
            continue
    return best


def _receipt_title(root: Path, package_dir: str) -> str:
    """The uploaded title from the newest upload receipt (or the package manifest) in a package dir."""
    folder = root / package_dir if package_dir else None
    if not folder or not folder.is_dir():
        return ""
    for path in sorted(folder.glob("PACKAGE_UPLOAD_RESULT*.json"), reverse=True) + [folder / "PACKAGE_MANIFEST.json"]:
        try:
            doc = json.loads(path.read_text())
        except (OSError, ValueError):
            continue
        title = (doc.get("package") or {}).get("title") or doc.get("title") or ""
        if title:
            return str(title)
    return ""


def uploads_index(root: Path | None = None) -> dict:
    """Map film key / short id → upload meta from each channel's UPLOADS.json (+ receipt privacy)."""
    if root is None:
        combined = {}
        for slug in channels.slugs():
            base = channels.checkout(slug)
            if base is not None:
                combined.update(uploads_index(base))
        return combined
    path = root / "00_Brand" / "Channel-Setup" / "social" / "UPLOADS.json"
    try:
        vids = json.loads(path.read_text()).get("videos", {})
    except (OSError, ValueError):
        return {}
    by_film: dict[str, list] = {}
    label = channels.label(channels.of_path(root))   # the channel whose register this is
    for vid, meta in vids.items():
        if meta.get("retired"):
            continue  # replaced/retired upload (e.g. black-dwarf v02/v04 → canonical 1NeQFVnzO2Q)
        kind = meta.get("kind") or "long"
        # The film number is in whichever path sits under the film's folder. A swap delivered from a read-back folder
        # has packageDir "jobs/readbacks/J1059/package", and only its file names the film: B1z2dv7m7Vk (025's Short for
        # Wed 11 Nov) had no card until 10 Nov 2026, while the copy it replaced still showed as scheduled.
        m = next((hit for hit in (re.search(r"02_Video-Projects/(\d{3})_", str(meta.get(k) or ""))
                                  for k in ("packageDir", "file", "thumb")) if hit), None)
        # A Short that belongs to no film (a standalone test Short, a dated-event Short) has no film folder in any of
        # its paths. It still gets a row, keyed by its video id: until 10 Nov 2026 such a Short had no card at all
        # until the day after it aired (J2515, the Titan Short of 10 Nov).
        if not m and kind != "short":
            continue
        film = m.group(1) if m else ""
        privacy = meta.get("privacyStatus") or meta.get("privacy") or ""
        publish_at = meta.get("publishAt") or ""
        # A swap's old copy is recorded with publishAt null (unscheduled) and supersededBy the new id. That null is a
        # read-back, not a gap: never fill it from a receipt. The package folder is shared with the new copy, so its
        # newest receipt is the NEW upload's slot (26 Oct 2026: dM1OgGPAYvw + OVLv9dxTcpE both showed scheduled).
        superseded = str(meta.get("supersededBy") or "")
        unscheduled = superseded or meta.get("unscheduledAt") or ("publishAt" in meta and meta.get("publishAt") is None)
        if not privacy or (not publish_at and not unscheduled):
            rp, ra = _receipt_privacy(root, meta.get("packageDir") or "", vid)
            privacy = privacy or rp
            publish_at = publish_at or ("" if unscheduled else ra)
        row = {
            "videoId": vid,
            "kind": kind,
            "film": film,
            "channel": label,
            "long": meta.get("long") or "",
            "file": meta.get("file") or "",
            "packageDir": meta.get("packageDir") or "",
            "privacyStatus": privacy,
            "publishAt": publish_at,
            "title": meta.get("title") or _receipt_title(root, meta.get("packageDir") or ""),
            "supersededBy": superseded,
        }
        if not film:
            key = lone_short_key(label, vid)
        else:
            key = f"{label}:{film}" if kind == "long" else f"{label}:{film}:S:{vid}"
        by_film.setdefault(key, []).append(row)
    return by_film


def lone_short_key(channel: str, vid: str) -> str:
    """The card key of a Short that belongs to no film. It is the key the same video gets once it is public and read
    from YouTube (`<channel>:YT:<id>`), so the card keeps its key, and anything hung on it, when the Short airs."""
    return f"{channel}:YT:{vid}"


def _norm_title(t: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", (t or "").lower().replace("’", "'").replace("'", ""))


def _newest_snapshot_rows():
    """(channel label, video row) for every video in each channel's newest readable daily snapshot."""
    for slug in channels.slugs():
        files = sorted((channels.analytics_dir(slug) / "snapshots").glob("*.json"))
        for path in reversed(files):
            try:
                rows = json.loads(path.read_text()).get("videos") or []
            except (OSError, ValueError, AttributeError):
                continue
            for v in rows:
                if isinstance(v, dict) and v.get("id") and v.get("title"):
                    yield channels.label(slug).upper(), v
            break


def snapshot_titles() -> dict:
    """videoId -> its title on YouTube, from each channel's newest daily snapshot. The snapshot lists every video,
    scheduled ones included, so a Short that is uploaded but not yet public still has its real title here. The
    public read below only knows public videos, and the board showed such a Short as "Scale" or "028 short mon30
    comets", the name of its folder (10 Nov 2026)."""
    return {v["id"]: v["title"] for _, v in _newest_snapshot_rows()}


def snapshot_slots() -> dict:
    """(channel label, "YYYY-MM-DDTHH:MM", "short"|"long") -> the titles of the videos YouTube has scheduled then.
    A card made from Ben's OK on a swap knows its slot but not its video id, and carried the working name of the
    cut ("Jenner smallpox test HC v04"). One video in that slot means that is the one."""
    out: dict = {}
    for label, v in _newest_snapshot_rows():
        if v.get("privacy") != "public" and v.get("publishAt") and v.get("format") in ("short", "long"):
            out.setdefault((label, str(v["publishAt"])[:16], v["format"]), []).append(v["title"])
    return out


def snapshot_states() -> dict:
    """videoId -> {privacy, publishAt, publishedAt} from each channel's newest daily snapshot (the 06:40 read of every
    video, private ones included)."""
    return {v["id"]: {"privacy": v.get("privacy") or "", "publishAt": v.get("publishAt") or "",
                      "publishedAt": v.get("publishedAt") or ""} for _, v in _newest_snapshot_rows()}


def overlay_youtube_truth(videos: list[dict], states: dict, film_air: dict) -> None:
    """Correct each card's YouTube state from the newest daily snapshot.

    A card's schedule came from its first upload receipt, which never learns of a later move. On 13 Dec 2026 the
    Schedule tab showed Higgins Boat (public since 5 Dec) on Tue 8 Dec and Uranus (moved to 20 Dec) on Wed 9 Dec.
    The snapshot is YouTube's own read: public stays public; a private video takes the snapshot's publishAt, or none.
    A long moved after the morning snapshot is recorded in its film's `air` in the same commit (the move job's rule),
    so a later `air` date for a still-private long wins, keeping the snapshot's time of day."""
    for video in videos:
        yt = video.get("youtube") or {}
        s = states.get(yt.get("videoId") or "")
        if not s:
            continue
        if s["privacy"] == "public":
            if yt.get("state") != "live":
                at = s["publishedAt"] or yt.get("publishAt") or ""
                yt.update(state="live", privacy="public", publishAt=at, publishAtLondon=london_slot(at) if at else "")
            continue
        at = s["publishAt"]
        air = film_air.get(video.get("key") or "") if video.get("type") == "long" else ""
        if at and air and air > at[:10]:
            at = air + at[10:]
            yt["movedAfterSnapshot"] = True
        if at:
            yt.update(state="scheduled", privacy=s["privacy"] or "private", publishAt=at, publishAtLondon=london_slot(at))
        elif yt.get("state") == "scheduled":
            yt.update(state="uploaded", privacy=s["privacy"] or "private", publishAt="", publishAtLondon="")
        video["youtube"] = yt


def title_from_slot(card: dict, slots: dict) -> str:
    """The YouTube title for a card with a scheduled slot and no video id, when exactly one video holds that slot."""
    yt = card.get("youtube") or {}
    if yt.get("videoId") or not yt.get("publishAt"):
        return ""
    hits = slots.get((card.get("channel"), str(yt["publishAt"])[:16], card.get("type"))) or []
    return hits[0] if len(hits) == 1 else ""


def public_index(root: Path | None = None) -> tuple[dict, str]:
    """videoId → {channel, title, format, publishedAt} from the Channel Tracker's public YouTube read."""
    path = (root / "05_Analytics" / "dashboard" / "data.json") if root else PUBLIC_DATA
    try:
        doc = json.loads(path.read_text())
    except (OSError, ValueError):
        return {}, ""
    out = {}
    for ch in doc.get("channels") or []:
        channel = channels.label_of_repo(ch.get("channel"))
        for v in ch.get("videos") or []:
            if v.get("id"):
                out[v["id"]] = {"channel": channel, "title": v.get("title") or "",
                                "format": v.get("format") or "", "publishedAt": v.get("publishedAt") or ""}
    return out, str(doc.get("generatedAt") or "")


def folder_titles(root: Path | None = None) -> dict:
    """'004' → 'JWST Discoveries That Change Everything' from the film folders (<NNN>_<Slug>) of the channel whose
    checkout `root` is. Where they sit is that channel's own setting: the first folder of its `pipeline.path`."""
    root = root or ROOT
    kept = Path(channels.pipeline(channels.of_path(root)).get("path") or "")
    base = root / kept.parts[0] if kept.parts else root
    out = {}
    try:
        for d in base.iterdir():
            m = re.match(r"(\d{3})_(.+)$", d.name)
            if m and d.is_dir():
                out.setdefault(m.group(1), m.group(2).replace("-", " ").strip())
    except OSError:
        pass
    return out


def match_public_long(title: str, channel: str, public: dict, used: set) -> str:
    """Video id of an unclaimed public long whose title matches (equal, or one a prefix of the other)."""
    n = _norm_title(title)
    if len(n) < 12:
        return ""
    for vid, p in public.items():
        if vid in used or p["channel"] != channel or p["format"] != "long":
            continue
        pn = _norm_title(p["title"])
        if pn == n or (len(n) >= 20 and (pn.startswith(n) or n.startswith(pn))):
            return vid
    return ""


def live_state(vid: str, pub: dict) -> dict:
    at = pub.get("publishedAt") or ""
    return {"state": "live", "videoId": vid, "publishAt": at, "privacy": "public",
            "url": f"https://youtu.be/{vid}", "publishAtLondon": london_slot(at)}


def clean_short_slug(slug: str) -> str:
    """'friday_2026-10-16_last_star' → 'Last star'; 'mon30_comets' → 'Comets'."""
    s = re.sub(r"^(?:mon|tue|wed|thu|fri|sat|sun)[a-z]*\d*_", "", slug, flags=re.I)
    s = re.sub(r"^\d{4}-\d{2}-\d{2}_", "", s)
    s = re.sub(r"^(?:lift|tease|cover|standalone|from_studio)_", "", s, flags=re.I)
    s = re.sub(r"_(?:cover|tease|v\d+)$", "", s, flags=re.I)
    s = s.replace("_", " ").strip()
    return (s[:1].upper() + s[1:]) if s else ""


def job_is_channel_wide(job: dict, keys: list[str]) -> bool:
    """Backlog/audit jobs that tag many films must not drive a single card's lane line."""
    if len(keys) >= 4:
        return True
    title = job.get("title") or ""
    return bool(re.match(r"^Backlog\b", title, re.I)) and len(keys) > 1


VIDEO_ID_RE = re.compile(r"(?<![A-Za-z0-9_-])[A-Za-z0-9_-]{11}(?![A-Za-z0-9_-])")


def keys_by_video_id(jobs_text: str, vid_keys: dict) -> list[str]:
    """Film keys for the YouTube ids a job names (Ben, 26 Oct 2026 00:15: new jobs must land on their film card)."""
    return sorted({vid_keys[m] for m in VIDEO_ID_RE.findall(jobs_text or "") if m in vid_keys})


def job_index(jobs: list[dict], overrides: dict, vid_keys: dict | None = None) -> dict[str, list[dict]]:
    """film key → live jobs (open/claimed/blocked), film-specific first. A job with no film number, film field or
    taskKeys still attaches when its title names a video id the board knows (`vid_keys`: id → long's film key)."""
    force = (overrides.get("jobFilms") or {}) if overrides else {}
    out: dict[str, list] = {}
    for j in jobs:
        if j.get("status") not in LIVE_STATUSES:
            continue
        keys = list(force.get(j["id"], [])) or job_targets(j) or keys_by_video_id(j.get("title") or "", vid_keys or {})
        if job_is_channel_wide(j, keys):
            continue
        for k in keys:
            out.setdefault(k, []).append(j)
    return out


def version_of(text: str) -> str:
    m = re.search(r"\bv(\d+[a-z]?)\b", text or "", re.I)
    return f"v{m.group(1)}" if m else ""


def waiting_on(lane: str, check: dict | None, jobs: list[dict], brief: dict, youtube: dict | None) -> tuple[str, str]:
    """(who, plain English line)."""
    if lane == "done" and youtube:
        if youtube["state"] == "live":
            since = (youtube.get("publishAtLondon") or "").rsplit(" ", 2)[0]
            return "YouTube", (f"Public on YouTube since {since}." if since else "Public on YouTube.")
        if youtube.get("publishAtLondon"):
            return "YouTube", f"Private, scheduled {youtube['publishAtLondon']}."
        return "YouTube", f"On YouTube as {youtube.get('privacy') or 'private'} ({youtube['videoId']})."

    if lane == "changes":
        who = "worker"
        if any(j.get("status") == "claimed" for j in jobs):
            by = next((j.get("by") for j in jobs if j.get("status") == "claimed"), "") or "worker"
            return by, f"Fixing your notes ({by})."
        if jobs:
            return "queue", "Your changes are queued; a worker picks them up next."
        return "Chief", "You asked for changes — no fix job is queued yet."

    if lane == "ready":
        if check and check.get("verdict") == "ok" and not check.get("handled"):
            return "Chief", "You OK'd it — waiting on Chief PASS."
        # parked-for-Chief jobs
        for j in jobs:
            blob = (j.get("title") or "") + " " + (j.get("body") or "") + " " + (j.get("result") or "")
            if j.get("status") == "blocked" and re.search(r"parked for Chief|for Chief", blob, re.I):
                return "Chief", "Waiting on Chief PASS."
        if (brief.get("you") or "").strip():
            return "Ben", (brief.get("youShort") or brief.get("you") or "Needs your OK.").split(".")[0] + "."
        return "Ben", "Ready for your OK."

    if lane == "progress":
        claimed = [j for j in jobs if j.get("status") == "claimed"]
        if claimed:
            by = claimed[0].get("by") or "worker"
            return by, f"{by} is working on it now."
        if jobs:
            j = jobs[0]
            return "queue", f"Queued: {(j.get('title') or 'work')[:80]}."
        return "worker", "Work is under way."

    # upcoming
    air = brief.get("timing") or ""
    if air:
        return "queue", f"Planned — {air}"
    return "queue", "Planned; no work started yet."


# ---- In progress while work is open on a film already on YouTube (Ben, 26 Oct 2026 00:15: "Can't see these jobs in
# the in progress lane"). A Done card with a job claimed now or next in the queue (open) shows in In progress with what
# is being done, and goes back to Done when those jobs finish. Blocked jobs (waiting for a date, an input, an OK or a
# blocked job) never pull a card back: HOS 005's go-public job J0241 keeps it in Done (#281).
ACTIVE_STATUSES = frozenset({"open", "claimed"})


def active_jobs(jobs: list[dict], held: frozenset | set = frozenset()) -> list[dict]:
    """Claimed jobs first, then open ones not queued `after` a blocked job (`held` = ids of blocked jobs)."""
    act = [j for j in jobs if j.get("status") == "claimed"
           or (j.get("status") == "open" and (j.get("after") or "") not in held)]
    return sorted(act, key=lambda j: (0 if j.get("status") == "claimed" else 1, str(j.get("id") or "")))


def job_what(j: dict) -> str:
    """'023 Venus VBaYRPp85Sw: arm thumbnail-only Test & Compare A (live ...) vs B, read back' → the work in a few words."""
    t = str(j.get("title") or "")
    t = re.sub(rf"^\s*(?:(?:{_labels_re()})\s*[:·-]?\s*)?\d{{3}}\b\s*", "", t)
    t = re.sub(r"^[^:]{0,40}?(?<![A-Za-z0-9_-])[A-Za-z0-9_-]{11}\s*:\s*", "", t)  # "Venus VBaYRPp85Sw: "
    t = re.sub(r"\s*\([^)]*\)", "", t)
    t = re.split(r",\s", t)[0]
    t = re.sub(r"\s+", " ", t).strip(" .:;-")
    return (t[:77] + "…") if len(t) > 78 else (t or "work")


def on_youtube_text(youtube: dict) -> str:
    if youtube.get("state") == "live":
        return "Live on YouTube"
    if youtube.get("publishAtLondon"):
        return f"Private, scheduled {youtube['publishAtLondon']}"
    return "On YouTube"


def working_line(youtube: dict, working: list[dict]) -> tuple[str, str]:
    j = working[0]
    claimed = j.get("status") == "claimed"
    who = (j.get("by") or "worker") if claimed else "queue"
    what = job_what(j) + (f" ({j.get('by')})" if claimed and j.get("by") else "")
    more = f" (+{len(working) - 1} more job{'s' if len(working) > 2 else ''})" if len(working) > 1 else ""
    return who, f"{on_youtube_text(youtube)} · {'now' if claimed else 'next'}: {what}{more}."


def derive_lane(
    *,
    youtube: dict | None,
    check: dict | None,
    jobs: list[dict],
    brief: dict,
    override_lane: str | None = None,
) -> str:
    if override_lane in LANES:
        return override_lane
    if youtube and youtube.get("videoId"):
        return "done"

    unhandled = bool(check) and not check.get("handled")
    change_check = unhandled and check.get("verdict") == "change"
    ok_check = unhandled and check.get("verdict") == "ok"
    change_jobs = [j for j in jobs if is_ben_changes_job(j)]
    other_jobs = [j for j in jobs if not is_ben_changes_job(j)]

    # Ben asked for changes: stay in Changes until the fix job is done and a new cut is ready.
    if change_check or change_jobs:
        # If the change jobs are all gone and brief/you asks for a rewatch → Ready for OK
        if change_check and not change_jobs and (brief.get("you") or "").strip() and not other_jobs:
            return "ready"
        if change_check or change_jobs:
            return "changes"

    if ok_check:
        # Ben OK'd: if release/build jobs are live → in progress; else ready for Chief.
        if other_jobs or change_jobs:
            return "progress"
        return "ready"

    you = (brief.get("you") or "").strip()
    if you and not ok_check:
        # Waiting on Ben's watch/OK (and he hasn't OK'd this version).
        if other_jobs and not change_jobs:
            # Worker still finishing something before the watch — progress wins only if claimed.
            if any(j.get("status") == "claimed" for j in other_jobs):
                return "progress"
        return "ready"

    # Chief review parked
    for j in jobs:
        blob = (j.get("title") or "") + " " + (j.get("body") or "")
        if j.get("status") == "blocked" and re.search(r"parked for Chief", blob, re.I):
            return "ready"

    if jobs:
        return "progress"
    return "upcoming"


def ok_note_for(lane: str, check: dict | None) -> str:
    """Calm line for a card Ben already OK'd that sits outside Ready for OK: nothing is asked of him."""
    if lane in ("ready", "changes", "done") or not check or check.get("handled") or check.get("verdict") != "ok":
        return ""
    when = _parse_iso(check.get("at"))
    what = str(check.get("version") or "this")
    on = f" on {when.astimezone(LONDON).strftime('%a %-d %b')}" if when else ""
    return f"You OK'd {what}{on}. Nothing needed from you."


# ---- Waiting on Ben: one explicit signal on the job (Ben, 25 Oct 2026 08:39: "the ones needed from me I can't see
# them on the board"). A job that is held until Ben OKs something, or that has a Chief PASS and waits on his watch,
# carries `awaits_ben` in jobs/queue.json (set with `jobs.py awaits <id> ...`). Every entry is one card in Ready for OK
# with a Play link to its file and its deadline, whether or not the Short is uploaded yet. Nothing here guesses from
# job titles. An entry is shown while its job is open/claimed/blocked, or, for a done job (a PASS waiting on Ben's
# watch), until Ben's tick for that version has been handled by the Chief.
AWAITS_FIELDS = ("what", "file", "version", "due", "airs", "ifNot", "card", "title", "channel", "number", "type")


def ask_entries(alljobs: list[dict]) -> list[dict]:
    """[{id, job, jobStatus, channel, number, title, type, what, file, version, due, airs, ifNot, card}] from every job
    whose `awaits_ben` is set (a dict, or a list of dicts for a job that holds several cuts)."""
    out = []
    for j in alljobs:
        raw = j.get("awaits_ben")
        if not raw or j.get("status") not in LIVE_STATUSES | {"done"}:
            continue
        items = raw if isinstance(raw, list) else [raw]
        items = [x for x in items if isinstance(x, dict) and not x.get("cleared")]
        for n, x in enumerate(items, 1):
            e = {k: str(x.get(k) or "") for k in AWAITS_FIELDS}
            for k in ("prev", "fixed"):  # lists: earlier check ids this cut replaces, and what the agents changed
                if x.get(k):
                    e[k] = x[k]
            e["destination"] = lp.entry_destination(j, x)  # this entry's own; '' = not said
            e["social"] = x.get("social") or {}
            e["id"] = j["id"] + (f".{n}" if len(items) > 1 else "")
            e["job"] = j["id"]
            e["jobStatus"] = j.get("status") or ""
            e["channel"] = (e["channel"] or channels.label_of_repo(j.get("repo"))).upper()
            e["number"] = e["number"] or str(j.get("film") or "")
            e["type"] = e["type"] if e["type"] in ("long", "short") else ("long" if e["card"] and ":S:" not in e["card"] else "short")
            e["version"] = e["version"] or version_of(Path(e["file"]).name.replace("_v", " v").replace("_", " "))
            out.append(e)
    return out


def ask_check_id(e: dict) -> str:
    return check_id(e["card"]) if e.get("card") else f"{e['channel']}-{e['id']}"


def _london_short(iso: str) -> str:
    t = _parse_iso(iso)
    return t.astimezone(LONDON).strftime("%a %-d %b %H:%M") if t else ""


def ask_line(e: dict) -> str:
    due = _london_short(e.get("due") or "")
    line = f"Your OK: {e.get('what') or 'watch this cut'}."
    if due:
        line += f" Needed by {due} London."
    if e.get("ifNot"):
        line += f" {e['ifNot'].rstrip('.')}."
    return line


def ask_live(e: dict, checks: dict) -> bool:
    """Still asks Ben? A done job's entry ends once the Chief has handled Ben's tick on that version."""
    if e.get("jobStatus") in LIVE_STATUSES:
        return True
    c = checks.get(ask_check_id(e)) or {}
    same = not e.get("version") or not c.get("version") or str(c.get("version")) == e["version"]
    return not (c and same and c.get("handled"))


def ask_waiting(e: dict, at: datetime | None = None) -> bool:
    """Could Ben still be about to watch this cut? Any live job's; and a finished job's until the cut's slot has passed.

    Checkers often close their own job as done and leave the watch with Ben (J7267, J7269, 28 Dec 2026). His card
    stayed up, but nothing made the copy it plays from, so it only opened iCloud Drive. A done entry with no date, or
    one whose dates have passed (J5504, the Dambusters cuts), is an old film nobody is waiting to watch."""
    if e.get("jobStatus") in LIVE_STATUSES:
        return True
    if e.get("jobStatus") != "done":
        return False
    at = at or datetime.now(timezone.utc)
    return any(t and t > at for t in (_parse_iso(e.get("due")), _parse_iso(e.get("airs"))))


def carry_destination(card: dict, e: dict) -> None:
    """Put this entry's own destination on its card, dropping any the card had from another cut. An entry that carries
    no such field (settle_ready's tick on the same card) leaves the card as it is."""
    for k in ("destination", "social"):
        if k in e:
            card.pop(k, None)
            if e[k]:
                card[k] = e[k]


def apply_ask(card: dict, e: dict, checks: dict, now: datetime) -> dict:
    """Put a card in Ready for OK for this entry. A tick on an older version (HOS 007's v03 change request) doesn't
    count against the new cut."""
    carry_destination(card, e)
    cid = ask_check_id(e)
    c = checks.get(cid)
    # An entry may name the cards it replaces (`prev`: check ids, e.g. a fix job that re-sends J2395.3 under its own
    # id) and what the agents changed (`fixed`: lines), so Ben sees what he flagged before under the new cut.
    prev = e.get("prev") or []
    prev = [prev] if isinstance(prev, str) else [p for p in prev if isinstance(p, str)]
    history = past_notes((c, e.get("version")), *[(checks.get(p), e.get("version")) for p in prev])
    fixed = [str(x)[:200] for x in (e.get("fixed") or []) if str(x).strip()] if isinstance(e.get("fixed"), list) else []
    if history:
        card["pastNotes"] = history
    if fixed:
        card["fixedNotes"] = fixed
    if c and e.get("version") and c.get("version") and str(c["version"]) != e["version"]:
        c = None
    unhandled = bool(c) and not c.get("handled")
    lane, ready_for, line = "ready", "Ben", ask_line(e)
    if unhandled and c.get("verdict") == "change":
        lane, ready_for, line = "changes", "", f"You asked for changes on {e.get('version') or 'this cut'}; {e['job']} is held."
    elif unhandled and c.get("verdict") == "ok":
        # Ben has answered: out of Ready for OK into "Approved, on its way" until a follow-on job carries it.
        card.update(checkId=cid, ask={k: e.get(k, "") for k in ("id", "job", "what", "due", "file", "version", "ifNot")},
                    check={"verdict": c.get("verdict"), "version": c.get("version"), "at": c.get("at"), "handled": False})
        return mark_approved(card, {"job": e["job"], "jobStatus": e.get("jobStatus") or "", "version": e.get("version") or "",
                                    "okAt": c.get("at") or "", "airs": e.get("airs") or "", "watch": e.get("watch"),
                                    "askJob": e["job"], "waiting": True}, now)
    flags = [f for f in card.get("flags") or [] if f.get("kind") not in ("deadline", "stuck")]
    due = _parse_iso(e.get("due"))
    if lane == "ready" and ready_for == "Ben" and due and now <= due <= now + timedelta(days=2):
        flags.append({"kind": "deadline", "text": f"OK needed by {_london_short(e['due'])}"})
    if lane == "ready" and not ((e.get("watch") or {}).get("url")):
        flags.append({"kind": "nofile", "text": f"Play link missing: {e.get('file') or 'no file named'}"})
    card.update(lane=lane, readyFor=ready_for, waitingOn=ready_for or "worker", line=line, flags=flags,
                version=e.get("version") or card.get("version") or "", checkId=cid, okNote="", collapsed=False,
                watch=e.get("watch") or card.get("watch"),
                ask={k: e.get(k, "") for k in ("id", "job", "what", "due", "file", "version", "ifNot")},
                check=({"verdict": c.get("verdict"), "version": c.get("version"), "at": c.get("at"),
                        "handled": bool(c.get("handled"))} if c else None))
    card["ask"]["dueText"] = _london_short(e.get("due") or "")
    card["ask"]["line"] = ask_line(e)
    return card


# ---- Already on YouTube (J2427, Ben 8 Nov 2026: "The 8 that passed, what is left to schedule these?"). An OK'd cut whose
# follow-on upload or swap is recorded in UPLOADS.json is scheduled (or live), not "waiting for the Chief". The ask and
# OK cards are keyed by job, so they never meet the upload's own card: match by the cut's file name (the UAT copy's
# "_PHONE" suffix dropped), or by the one live video id of the right kind that the delivering job's result names.
def _register_paths(root: Path) -> list[Path]:
    """Every upload register the board can read: the studio's own, the per-channel registers the studio keeps beside it
    (social/<slug>/), and, for the live studio only, each other channel's register in its own checkout (27 Nov 2026:
    only the studio's own was read, so two Shorts uploaded on 24 Nov sat in Passed as "waiting for the upload")."""
    social = root / "00_Brand" / "Channel-Setup" / "social"
    paths = [social / "UPLOADS.json", *(social / slug / "UPLOADS.json" for slug in channels.slugs())]
    if root == ROOT:
        for slug in channels.slugs():
            base = channels.checkout(slug)
            if base and base != root:
                paths.append(base / "00_Brand" / "Channel-Setup" / "social" / "UPLOADS.json")
    return paths


def _release_dates(root: Path) -> dict:
    """{videoId: airDate} from the per-film 10_Shorts/SHORTS_RELEASE.json a channel keeps (some channels record their
    Shorts' publish times there, not in their upload register)."""
    out: dict = {}
    bases = [root] + ([b for b in (channels.checkout(s) for s in channels.slugs()) if b and b != root] if root == ROOT else [])
    for base in bases:
        for path in sorted(base.glob("02_Video-Projects/*/10_Shorts/SHORTS_RELEASE.json")):
            try:
                shorts = json.loads(path.read_text()).get("shorts") or []
            except (OSError, ValueError, AttributeError):
                continue
            for item in shorts:
                if isinstance(item, dict) and item.get("id") and item.get("airDate"):
                    out[str(item["id"])] = str(item["airDate"])
    return out


def _register_label(path: Path, root: Path) -> str:
    """The channel label of an upload register: social/<slug>/ names it; else the checkout it sits in."""
    parent = path.parent.name
    if parent in channels.slugs():
        return channels.label(parent).upper()
    try:
        return channels.label(channels.of_path(path.parents[3] if len(path.parents) > 3 else root)).upper()
    except (KeyError, ValueError, IndexError):
        return ""


def upload_files(root: Path | None = None) -> dict:
    """{"file": {basename: row}, "id": {videoId: row}, "short": {"<CH>:<short_id>": row}} for every live upload (not
    retired, not swapped out). A row unscheduled on YouTube (publishAt recorded as null, or unscheduledAt set) carries
    `unscheduled` and no publishAt: that null is a read-back, never filled from a release file (J4202)."""
    root = root or ROOT
    dates = _release_dates(root)
    out: dict = {"file": {}, "id": {}, "short": {}}
    for path in _register_paths(root):
        try:
            vids = json.loads(path.read_text()).get("videos", {})
        except (OSError, ValueError, AttributeError):
            continue
        label = None
        for vid, meta in vids.items():
            if not isinstance(meta, dict) or meta.get("retired") or meta.get("supersededBy") or vid in out["id"]:
                continue
            unscheduled = bool(meta.get("unscheduledAt")) or ("publishAt" in meta and meta.get("publishAt") is None)
            privacy = meta.get("privacyStatus") or meta.get("privacy") or ""
            row = {"videoId": vid, "kind": meta.get("kind") or "long",
                   "publishAt": "" if unscheduled else (meta.get("publishAt") or dates.get(vid) or ""),
                   "privacyStatus": privacy}
            if unscheduled and privacy != "public":
                row["unscheduled"] = True
            out["id"][vid] = row
            if meta.get("file"):
                out["file"].setdefault(Path(str(meta["file"])).name, row)
            if meta.get("short_id"):
                label = _register_label(path, root) if label is None else label
                if label:
                    out["short"].setdefault(f"{label}:{meta['short_id']}", row)
    return out


def _cut_name(path: str) -> str:
    name = Path(str(path or "")).name
    return re.sub(r"_PHONE(?=\.[A-Za-z0-9]+$)", "", name)


def matched_upload(e: dict, files: dict | None, result: str = "") -> dict | None:
    """The upload that carries this OK'd cut, if it is on YouTube as Private + scheduled or Public."""
    files = files or {}
    by_file = files.get("file") or {}
    row = by_file.get(_cut_name(e.get("file") or ""))
    if row is None and e.get("version"):
        row = by_file.get(_cut_name(f"{e['version']}.mp4"))
    if row is None and result:
        ids = {x for x in re.findall(r"(?<![A-Za-z0-9_-])[A-Za-z0-9_-]{11}(?![A-Za-z0-9_-])", result)}
        rows = [(files.get("id") or {}).get(x) for x in ids]
        rows = [r for r in rows if r and r.get("kind") == (e.get("type") or r.get("kind"))]
        row = rows[0] if len(rows) == 1 else None
    if row and (row.get("privacyStatus") == "public" or row.get("publishAt")):
        return row
    return None


def registered_upload(e: dict, files: dict | None, result: str = "") -> dict | None:
    """The registered upload of this OK'd cut, scheduled or not: by the cut's file name, by its card's short id
    (WW2:004-S1), or by the one video id of the right kind the delivering job's result names. The register is the
    truth about the slot; the OK's planned `airs` and the job's old read-back text are not (J4202: FOH Short 004-S1
    sat on the Schedule for its 30 Nov slot after it was unscheduled to Private on 29 Nov)."""
    files = files or {}
    by_file = files.get("file") or {}
    row = by_file.get(_cut_name(e.get("file") or ""))
    if row is None and e.get("type") == "short":
        shorts = files.get("short") or {}
        ch = str(e.get("channel") or "").upper()
        card = str(e.get("card") or "")
        row = shorts.get(card) or (shorts.get(f"{ch}:{e['number']}") if ch and e.get("number") else None)
    if row is None and result:
        ids = {x for x in re.findall(r"(?<![A-Za-z0-9_-])[A-Za-z0-9_-]{11}(?![A-Za-z0-9_-])", result)}
        rows = [(files.get("id") or {}).get(x) for x in ids]
        rows = [r for r in rows if r and r.get("kind") == (e.get("type") or r.get("kind"))]
        row = rows[0] if len(rows) == 1 else None
    return row


def settle_unscheduled(videos: list[dict], card: dict, row: dict) -> None:
    """An OK'd cut that is on YouTube but unscheduled (Private, no publishAt): it is off the Schedule. The job-keyed OK
    card is dropped when the video has a card of its own; otherwise it shows Private, not scheduled."""
    vid = row["videoId"]
    if str(card.get("key") or "").split(":")[1:2] in (["ASK"], ["OK"]) and \
            any(v is not card and (v.get("youtube") or {}).get("videoId") == vid for v in videos):
        videos.remove(card)
        return
    card.update(lane="done", readyFor="", waitingOn="YouTube", flags=[], okNote="", collapsed=False,
                youtube=youtube_state(None, row), air="", airText="", line="Private on YouTube, not scheduled.")
    card.pop("ask", None)
    card.pop("approved", None)


def settle_uploaded(videos: list[dict], card: dict, row: dict, now: datetime) -> None:
    """Move an OK'd card that is already on YouTube to Done (scheduled/live). A job-keyed ask/OK card that duplicates the
    video's own card, or whose video aired over a day ago, is dropped: the video's own card or the tracker has it."""
    own = str(card.get("key") or "").split(":")[1:2] in (["ASK"], ["OK"])
    vid = row["videoId"]
    other = any(v is not card and (v.get("youtube") or {}).get("videoId") == vid for v in videos)
    pub = _parse_iso(row.get("publishAt"))
    if own and (other or (pub and now > pub + timedelta(days=1))):
        videos.remove(card)
        return
    # A card with other work still running (031's long is scheduled while its Short 2 upload is queued) is still
    # scheduled: the running work shows on its own card.
    yt = youtube_state(None, row)
    card.update(lane="done", readyFor="", waitingOn="YouTube", flags=[], okNote="", collapsed=False, youtube=yt,
                line=(f"Private, scheduled {yt['publishAtLondon']}." if yt["state"] == "scheduled" else "On YouTube."))
    card.pop("ask", None)
    card.pop("approved", None)


def settle_on_youtube(videos: list[dict], files: dict | None, now: datetime) -> None:
    """A card waiting in Passed with no delivery work in flight that is already on YouTube is done, not waiting for an
    upload. 27 Nov 2026: a long live since 24 Nov and two Shorts uploaded on 24 Nov all said "Waiting for the Chief to
    queue the upload". A card whose OK has a job still running stays put: that job may be a
    swap onto the live video."""
    for v in list(videos):
        if v.get("lane") != "approved" or (v.get("approved") or {}).get("state") not in (None, "", "waiting", "uploaded"):
            continue
        yt = v.get("youtube") or {}
        if yt.get("videoId") and yt.get("state") in ("live", "scheduled", "uploaded"):
            v.update(lane="done", readyFor="", waitingOn="YouTube", okNote="", collapsed=False,
                     line=(f"Private, scheduled {yt.get('publishAtLondon')}." if yt.get("state") == "scheduled" else "On YouTube."))
            v.pop("approved", None)
            v.pop("ask", None)
            continue
        cut = {"file": (v.get("ask") or {}).get("file") or (v.get("watch") or {}).get("file") or "",
               "version": "", "type": v.get("type")}
        row = matched_upload(cut, files) if cut["file"] else None
        if row:
            settle_uploaded(videos, v, row, now)


def card_names(videos: list[dict]) -> dict:
    """{name: card} by each card's key and every name its ask gave it (`aliases`)."""
    by_key = {v["key"]: v for v in videos}
    for v in videos:
        for name in v.get("aliases") or []:
            by_key.setdefault(name, v)
    return by_key


def ask_card(e: dict) -> dict:
    """A card of its own for an entry with no existing card (a Short not uploaded yet, a re-cut swap).

    It keeps the name the ask gave it (`card`) as an alias: the upload job names that card in `delivers` or
    `approved_from` (25 Nov 2026: WW2 001-S1 was uploaded by J3646, but the board kept "waiting for an upload job" on
    WW2:ASK:J3542 for 17 hours because nothing matched the two names)."""
    airs = e.get("airs") or ""
    return {"key": f"{e['channel']}:ASK:{e['id']}", "aliases": [e["card"]] if e.get("card") else [],
            "checkId": ask_check_id(e), "channel": e["channel"],
            "number": e.get("number") or "", "title": e.get("title") or e.get("what") or e["id"], "type": e["type"],
            "version": e.get("version") or "", "air": airs[:10], "airText": london_slot(airs) if airs else "",
            "lane": "ready", "line": "", "waitingOn": "Ben", "readyFor": "Ben", "notes": [], "flags": [], "okNote": "",
            "youtube": None, "watch": e.get("watch"), "jobs": [{"id": e["job"], "status": e.get("jobStatus"), "title": "",
            "by": "", "kind": ""}], "check": None, "shortId": "", "parent": "", "collapsed": False}


def add_asks(videos: list[dict], asks: list[dict], checks: dict, now: datetime, files: dict | None = None) -> None:
    by_key = card_names(videos)
    for e in asks or []:
        if not ask_live(e, checks):
            continue
        card = by_key.get(e.get("card") or "")
        if card is None:
            card = ask_card(e)
            videos.append(card)
            by_key[card["key"]] = card
            for name in card["aliases"]:
                by_key.setdefault(name, card)
        apply_ask(card, e, checks, now)
        row = matched_upload(e, files)
        if row and card.get("lane") == "approved":
            settle_uploaded(videos, card, row, now)
            if card not in videos:
                by_key.pop(card["key"], None)
        elif row and card.get("lane") == "ready" and not card.get("youtube"):
            card["youtube"] = youtube_state(None, row)
            if row.get("publishAt") and not card.get("airText"):
                card["airText"] = london_slot(row["publishAt"])
                card["air"] = str(row["publishAt"])[:10]


# ---- Approved, on its way (Ben, 25 Oct 2026 14:13: "Ones I approve can they go into a waiting for deployment lane or
# something? Need to know the ones I approve are still in the pipeline"). A job that delivers a cut Ben OK'd carries
# `approved_from` in jobs/queue.json (`jobs.py approved <job> --from <asking job>`, or `jobs.py add --approved-from`,
# or `jobs.py awaits <job> --clear --ok`). Its card sits in this lane with the job's live status until the job is done
# and the upload reads back Private + scheduled (or Public); then it moves to Done. Warning style when the job is
# blocked or cancelled, when it is done but nothing read back, or when it will miss the air time.
APPROVED_FIELDS = ("what", "file", "version", "airs", "card", "title", "number", "type", "channel", "job", "askId",
                   "okAt", "okRef")
READBACK_RE = re.compile(r"\b(?:private|public)\b[^\n]{0,160}?\b(?:publishAt|scheduled|read ?back|live)\b"
                         r"|\b(?:publishAt|scheduled|read ?back)\b[^\n]{0,160}?\b(?:private|public)\b", re.I)


def approved_entries(alljobs: list[dict]) -> list[dict]:
    """One entry per job with `approved_from`: what Ben OK'd plus the delivering job's live state."""
    out = []
    by_id = {j.get("id"): j for j in alljobs}
    for j in alljobs:
        a = j.get("approved_from")
        if not isinstance(a, dict) or j.get("status") not in LIVE_STATUSES | {"done", "cancelled"}:
            continue
        e = {k: str(a.get(k) or "") for k in APPROVED_FIELDS}
        e["destination"] = lp.approved_destination(a, j, by_id.get(a.get("job") or ""))
        e["social"] = a.get("social") or {}
        e["askJob"] = e.pop("job") or j["id"]
        e["id"] = e["job"] = j["id"]
        e["jobStatus"] = j.get("status") or ""
        e["channel"] = (e["channel"] or channels.label_of_repo(j.get("repo"))).upper()
        e["number"] = e["number"] or str(j.get("film") or "")
        e["type"] = e["type"] if e["type"] in ("long", "short") else ("long" if e["card"] and ":S:" not in e["card"] else "short")
        e["version"] = e["version"] or version_of(Path(e["file"]).name.replace("_v", " v").replace("_", " "))
        e["by"] = j.get("by") or ""
        e["after"] = j.get("after") or ""
        e["notBefore"] = j.get("not_before") or ""
        e["etaMin"] = int(j.get("eta_min") or 0)
        e["progress"] = j.get("progress") if isinstance(j.get("progress"), dict) else {}
        e["result"] = str(j.get("result") or "")[:600]
        hist = [h for h in (j.get("history") or []) if isinstance(h, dict)]
        e["blockedWhy"] = e["result"] or next((str(h.get("what") or "")[9:160] for h in reversed(hist) if str(h.get("what") or "").startswith("blocked:")), "")
        e["doneAt"] = next((str(h.get("at") or "") for h in reversed(hist) if str(h.get("what") or "").startswith("done")), "")
        e["cancelledAt"] = next((str(h.get("at") or "") for h in reversed(hist) if str(h.get("what") or "").startswith("cancelled")), "")
        out.append(e)
    return out


def read_back(e: dict, card: dict | None) -> bool:
    """Done and on YouTube as Private + scheduled (or Public): the card's own YouTube state says so, or the job's result
    reports the read-back."""
    if e.get("jobStatus") != "done":
        return False
    yt = (card or {}).get("youtube") or {}
    if yt.get("state") == "live" or (yt.get("state") == "scheduled" and yt.get("publishAt")
                                     and (not e.get("airs") or str(yt.get("publishAt"))[:16] == str(e.get("airs"))[:16])):
        return True
    return bool(READBACK_RE.search(e.get("result") or ""))


def approved_state(e: dict, jobs_by_id: dict, now: datetime) -> tuple[str, str, str]:
    """(state, plain status line, warning or "")."""
    st, job = e.get("jobStatus") or "", e.get("job") or ""
    warn = ""
    if e.get("waiting"):
        state, line = "waiting", ("Waiting for the Chief to queue it." if not job
                                  else f"Waiting for the Chief to start {job}." if st in LIVE_STATUSES or not st
                                  else f"Waiting for the Chief to queue the upload after {job}.")
    elif st == "claimed":
        p = e.get("progress") or {}
        step = f", step {p.get('step')} of {p.get('of')}" if p.get("of") else ""
        state, line = "working", f"{e.get('by') or 'A worker'} is on it{step}."
    elif st == "open":
        dep = jobs_by_id.get(e.get("after") or "")
        nb = _parse_iso(e.get("notBefore"))
        if dep and dep.get("status") != "done":
            state, line = "queued", f"Queued after {dep['id']}."
        elif nb and nb > now:
            state, line = "queued", f"Queued; starts {_london_short(e['notBefore'])} London."
        else:
            state, line = "queued", "Queued; the next free worker picks it up."
    elif st == "blocked":
        dep = jobs_by_id.get(e.get("after") or "")
        if dep and dep.get("status") != "done":
            state, line = "blocked", f"Waiting for {dep['id']}: {dep.get('title') or 'required correction'}."
            if e.get("result"):
                line += " " + e["result"]
        else:
            state, line = "blocked", "Waiting" + (f": {e['result'] or e.get('blockedWhy')}" if e.get("result") or e.get("blockedWhy") else ".")
        warn = line
    elif st == "cancelled":
        state, line = "cancelled", "Cancelled after your OK."
        warn = f"{job} was cancelled: what you OK'd is not on its way"
    else:  # done, not read back yet
        state, line = "uploaded", "Done; waiting for YouTube to read back Private + scheduled."
        done_at = _parse_iso(e.get("doneAt"))
        if done_at and now - done_at > timedelta(hours=6):
            warn = "Done over 6 h ago but no Private + scheduled read-back"
    airs = _parse_iso(e.get("airs"))
    if not warn and airs and state in ("waiting", "queued", "working", "blocked"):
        need = timedelta(minutes=max(2 * (e.get("etaMin") or 60), 120))
        if airs - now < need:
            warn = (f"Will miss its air time ({_london_short(e['airs'])} London)" if airs > now
                    else f"Air time {_london_short(e['airs'])} London has passed")
    return state, line, warn


def mark_approved(card: dict, e: dict, now: datetime, jobs_by_id: dict | None = None) -> dict:
    carry_destination(card, e)
    state, status, warn = approved_state(e, jobs_by_id or {}, now)
    prelaunch = any(c["label"] == card.get("channel") and c.get("launch_state") == "prelaunch"
                    for c in channels.all_channels())
    if prelaunch:
        state, status, warn = "waiting", "Approved; waiting for YouTube connection.", ""
    ok_at = _parse_iso(e.get("okAt"))
    ok_txt = ok_at.astimezone(LONDON).strftime("%a %-d %b %H:%M") if ok_at else ""
    version = e.get("version") or card.get("version") or ""
    flags = [f for f in card.get("flags") or [] if f.get("kind") not in ("deadline", "stuck", "nofile", "approved")]
    if warn:
        flags.append({"kind": "approved", "text": warn})
    airs = e.get("airs") or ""
    p = e.get("progress") or {}
    card.update(lane="approved", readyFor="", waitingOn=e.get("by") or ("Chief" if state == "waiting" else "queue"),
                line=f"You OK'd {version or 'it'}" + (f" on {ok_txt}" if ok_txt else "") + ". "
                     + (f"{e['job']}: {status}" if e.get("job") and state != "waiting" else status),
                flags=flags, okNote="", collapsed=False, version=version, watch=e.get("watch") or card.get("watch"),
                approved={"job": e.get("job") or "", "askJob": e.get("askJob") or "", "state": state, "status": status,
                          "warn": warn, "version": version, "okAt": e.get("okAt") or "", "okAtText": ok_txt,
                          "airs": airs, "airsText": _london_short(airs), "what": e.get("what") or "",
                          "step": p.get("step") if state == "working" else None, "of": p.get("of") if state == "working" else None})
    if prelaunch:
        card["waitingOn"] = "YouTube connection"
    if airs and not card.get("airText"):
        card["airText"] = london_slot(airs)
        card["air"] = airs[:10]
    return card


def approved_card(e: dict) -> dict:
    airs = e.get("airs") or ""
    return {"key": f"{e['channel']}:OK:{e['job']}", "aliases": [e["card"]] if e.get("card") else [],
            "checkId": f"{e['channel']}-{e['job']}", "channel": e["channel"],
            "number": e.get("number") or "", "title": e.get("title") or e.get("what") or e["job"], "type": e["type"],
            "version": e.get("version") or "", "air": airs[:10], "airText": london_slot(airs) if airs else "",
            "lane": "approved", "line": "", "waitingOn": "", "readyFor": "", "notes": [], "flags": [], "okNote": "",
            "youtube": None, "watch": e.get("watch"), "jobs": [{"id": e["job"], "status": e.get("jobStatus"),
            "title": "", "by": e.get("by") or "", "kind": ""}], "check": None, "shortId": "", "parent": "", "collapsed": False}


def newest_approvals(entries: list[dict]) -> list[dict]:
    """Ben's latest OK wins: an OK on an older cut is dropped once he has OK'd a later version of the same card for
    the same destination (29 Dec 2026: a long's card said v02 while the v03 he OK'd a day later was the one scheduled)."""
    last: dict[tuple, dict] = {}
    name = lambda e: (e.get("card") or "", e.get("destination") or "")
    for e in entries or []:
        if e.get("card") and e.get("version") and _parse_iso(e.get("okAt")) and e.get("jobStatus") != "cancelled":
            cur = last.get(name(e))
            if cur is None or _parse_iso(e["okAt"]) > _parse_iso(cur["okAt"]):
                last[name(e)] = e
    out = []
    for e in entries or []:
        top, ok = last.get(name(e)), _parse_iso(e.get("okAt"))
        if top is not None and top is not e and ok and e.get("version") and e["version"] != top["version"] \
                and ok < _parse_iso(top["okAt"]):
            continue
        out.append(e)
    return out


def add_approved(videos: list[dict], entries: list[dict], jobs_by_id: dict, now: datetime,
                 files: dict | None = None) -> None:
    by_key = card_names(videos)
    for e in newest_approvals(entries):
        if e.get("jobStatus") == "cancelled":
            # shown with a warning for 2 days (or until it would have aired), so Ben sees it didn't go ahead
            gone, airs = _parse_iso(e.get("cancelledAt")), _parse_iso(e.get("airs"))
            if (airs and now > airs) or not gone or now - gone > timedelta(days=2):
                continue
        card = by_key.get(e.get("card") or "")
        if card is not None and card.get("lane") == "ready" and card.get("readyFor") == "Ben" and \
                (card.get("ask") or {}).get("version") not in ("", None, e.get("version")):
            continue  # a newer cut of the same video asks Ben again: that ask wins
        reg = registered_upload(e, files, e.get("result") or "") if e.get("jobStatus") == "done" else None
        if reg and reg.get("unscheduled"):
            # The register says unscheduled: neither the OK's planned slot nor the job's old read-back puts it back.
            if card is None:
                card = approved_card(e)
                videos.append(card)
                by_key[card["key"]] = card
            settle_unscheduled(videos, card, reg)
            if card not in videos:
                by_key.pop(card["key"], None)
            continue
        row = matched_upload(e, files, e.get("result") or "") if e.get("jobStatus") == "done" else None
        if row and (not read_back(e, card) or not ((card or {}).get("youtube") or {}).get("publishAt")):
            if card is None:
                card = approved_card(e)
                videos.append(card)
                by_key[card["key"]] = card
            settle_uploaded(videos, card, row, now)
            if card not in videos:
                by_key.pop(card["key"], None)
            continue
        if read_back(e, card):
            if card is None:
                airs = _parse_iso(e.get("airs"))
                if airs and now > airs + timedelta(days=1):
                    continue  # aired: the Channel Tracker's public read has it
                card = approved_card(e)
                videos.append(card)
                by_key[card["key"]] = card
            if card.get("lane") != "done" and not card.get("working"):
                card.update(lane="done", readyFor="", waitingOn="YouTube", flags=[], okNote="", collapsed=False,
                            line=f"Private, scheduled {london_slot(e.get('airs'))}." if e.get("airs") else "On YouTube.")
                card["youtube"] = card.get("youtube") or {"state": "scheduled", "videoId": "", "publishAt": e.get("airs") or "",
                                                          "privacy": "private", "url": "", "publishAtLondon": london_slot(e.get("airs"))}
            card.pop("ask", None)
            continue
        if card is None:
            card = approved_card(e)
            videos.append(card)
            by_key[card["key"]] = card
        mark_approved(card, e, now, jobs_by_id)


def settle_ready(videos: list[dict], now: datetime) -> None:
    """Ready for OK holds only what waits on Ben: an OK'd card waiting on the Chief goes to Approved, on its way; a
    card parked for a Chief PASS that Ben hasn't seen yet is still in progress."""
    for v in videos:
        if v.get("lane") != "ready" or v.get("readyFor") in ("", "Ben"):
            continue
        c = v.get("check") or {}
        if c.get("verdict") == "ok" and not c.get("handled"):
            mark_approved(v, {"job": next((j.get("id") for j in v.get("jobs") or []), ""),
                              "jobStatus": "", "waiting": True, "version": c.get("version") or v.get("version") or "",
                              "okAt": c.get("at") or ""}, now)
        else:
            v.update(lane="progress", readyFor="", waitingOn="Chief", line="Waiting on the Chief's check.")


def flags_for(
    *,
    key: str,
    lane: str,
    check: dict | None,
    jobs: list[dict],
    brief: dict,
    now: datetime,
) -> list[dict]:
    flags = []
    unhandled = bool(check) and not check.get("handled")
    if unhandled and check.get("verdict") in ("ok", "change") and not jobs:
        flags.append({"kind": "stuck", "text": "No job queued"})

    you = (brief.get("you") or "").strip()
    if you and unhandled and check.get("verdict") == "ok":
        # Chief-only housekeeping (Ben, 25 Oct 01:00: a red "asks for your OK" on an OK'd card read as an ask).
        # Ben's board hides audience=chief flags; the Chief still sees it in tracker.json and the CLI print.
        flags.append({"kind": "chief", "audience": "chief",
                      "text": "Chief: brief text still asks Ben for an OK he already gave; update the brief"})

    # Deadline: youWhen / you deadline within 2 days, or air within 3 days while not done.
    if lane == "ready":
        deadline = _parse_iso(brief.get("youWhen")) or _parse_iso(
            next((s.get("when") for s in (brief.get("steps") or [])
                  if not s.get("done") and s.get("who") in ("Ben", "Ready for you")), None)
        )
        if deadline and now <= deadline <= now + timedelta(days=2):
            flags.append({"kind": "deadline", "text": f"OK needed by {deadline.astimezone(LONDON).strftime('%-d %b')}"})
    return flags


def short_title_from_path(meta: dict) -> str:
    if meta.get("title"):
        return str(meta["title"])
    pkg = str(meta.get("packageDir") or meta.get("file") or "")
    m = re.search(r"10_Shorts/([^/]+)", pkg)
    if m and m.group(1) != "from_studio":
        return clean_short_slug(m.group(1))[:60] or "Short"
    m = re.search(r"/([^/]+?)(?:_short)?(?:_v\d+)?\.mp4$", pkg)
    if m and not re.fullmatch(r"[A-Za-z0-9_-]{11}", m.group(1)):
        return clean_short_slug(m.group(1))[:60] or "Short"
    return ""


def watch_format(watch):
    """Use an explicit format or a recorded Short asset path, never an opaque URL/title."""
    if not isinstance(watch, dict):
        return ""
    if watch.get('type') in ('long', 'short'):
        return watch['type']
    file = str(watch.get('file') or '').replace('\\', '/')
    return 'short' if re.search(r'(?:^|/)10_Shorts/|(?:^|/)[^/]*_short(?:_v\d+[a-z0-9-]*)?(?:_PHONE)?\.mp4$', file, re.I) else ''


def planned_shorts_count(channel: str) -> int:
    """How many planned Short cards an upcoming long gets on Videos → Backlog."""
    try:
        return channels.planned_shorts(str(channel or ""))
    except KeyError:
        return 0   # not a channel in the registry


def planned_short_key(parent_key: str, index: int) -> str:
    """Stable key with no YouTube id: HOS:012:S:planned-1."""
    return f"{parent_key}:S:{PLANNED_SHORT_TOKEN}-{index}"


def is_planned_short_key(key: str) -> bool:
    return bool(re.search(rf":S:{re.escape(PLANNED_SHORT_TOKEN)}-\d+$", str(key or "")))


def parent_has_uploaded_shorts(parent_key: str, *, videos: list[dict], uploads: dict) -> bool:
    """True when the long already has a real Short upload / YouTube id (not a planned placeholder)."""
    prefix = f"{parent_key}:S:"
    for key, rows in (uploads or {}).items():
        if not str(key).startswith(prefix) or is_planned_short_key(key):
            continue
        for row in rows or []:
            if row.get("videoId") and not row.get("supersededBy"):
                return True
    for v in videos:
        if v.get("parent") != parent_key or v.get("type") != "short":
            continue
        if is_planned_short_key(v.get("key") or ""):
            continue
        yt = ((v.get("youtube") or {}).get("videoId") or "").strip()
        sid = str(v.get("shortId") or "").strip()
        if yt or sid:
            return True
    return False


def planned_short_title(index: int, film_title: str, script_title: str = "") -> str:
    """Prefer an existing script title; otherwise 'Short N · {film title}'."""
    name = (script_title or "").strip()
    if name:
        return name
    film = (film_title or "").strip() or "film"
    return f"Short {index} · {film}"


def add_planned_shorts(
    videos: list[dict],
    *,
    uploads: dict,
    film_lanes: dict,
    now: datetime,
    public: dict | None = None,
    public_at: str = "",
    held: frozenset | set = frozenset(),
    titles_by_parent: dict | None = None,
) -> None:
    """Append planned Short cards for upcoming longs with no uploaded Shorts yet.

    Board-only: no YouTube ids, no UPLOADS rows, no production jobs. Counts follow the
    locked weekly cadence (HOS 4, Orbit 2). Copy the parent's air date when it has one;
    undated parents (Orbit far-future backlog) get undated planned Shorts — never invent
    Sundays/Wednesdays or 11:30 slots.
    """
    titles_by_parent = titles_by_parent or {}
    have = {v.get("key") for v in videos}
    parents = [v for v in list(videos) if v.get("type") == "long"]
    for parent in parents:
        if parent.get("lane") != "upcoming":
            continue
        air = str(parent.get("air") or "").strip()
        # Keep a real YYYY-MM-DD when present; empty air is allowed (do not invent dates).
        if air and not re.match(r"^\d{4}-\d{2}-\d{2}", air):
            continue
        channel = str(parent.get("channel") or "")
        count = planned_shorts_count(channel)
        if count < 1:
            continue
        parent_key = str(parent.get("key") or "")
        if not parent_key or parent_has_uploaded_shorts(parent_key, videos=videos, uploads=uploads):
            continue
        # A YouTube id on the long itself means it is past backlog planning for Shorts.
        if ((parent.get("youtube") or {}).get("videoId") or "").strip():
            continue
        num = str(parent.get("number") or "")
        film_title = str(parent.get("title") or "")
        script_titles = titles_by_parent.get(parent_key) or []
        for i in range(1, count + 1):
            skey = planned_short_key(parent_key, i)
            if skey in have:
                continue
            title = planned_short_title(i, film_title, script_titles[i - 1] if i - 1 < len(script_titles) else "")
            videos.append(_card(
                key=skey, channel=channel, number=num, title=title,
                vtype="short", air=air, brief={},
                release=None, upload_rows=[],
                jobs=[], check=None, watch=None,
                override_lane=film_lanes.get(skey), now=now,
                short_id="", parent=parent_key, public=public or {}, public_at=public_at, held=held,
            ))
            have.add(skey)


def film_rows(slug: str, doc) -> list[dict]:
    """One channel's film document as rows {num, title, air, release, upload}, whichever way the channel keeps it:
    one pipeline document (`{"films": [{id, title, air, upload}]}`) or a list of per-film status documents
    (`[{film, title, air, release}]`). The kind is the channel's own setting, never which channel it is."""
    if channels.pipeline(slug).get("kind") == "pipeline_json":
        rows = (doc or {}).get("films") or [] if isinstance(doc, dict) else []
        return [{"num": str(f.get("id") or ""), "title": f.get("title") or "", "air": f.get("air") or "", "release": None,
                 "upload": f.get("upload") if isinstance(f.get("upload"), dict) and f["upload"].get("videoId") else None,
                 "status_files": False} for f in rows]
    return [{"num": str(f.get("film") or ""), "title": f.get("title") or "", "air": f.get("air") or "",
             "release": f.get("release"), "upload": None, "status_files": True} for f in (doc or [])]


def handled_checks(checks: dict, alljobs: list[dict]) -> dict:
    """Overlay durable queue acknowledgements; never consume a newer tap or a request for changes."""
    result = {k: dict(v) for k, v in checks.items()}
    for job in alljobs:
        receipt = job.get("board_ok") or {}
        tick = result.get(receipt.get("id"))
        if (receipt.get("handled") and job.get("status") in LIVE_STATUSES | {"done"}
                and tick and tick.get("verdict") == "ok" and tick.get("at") == receipt.get("at")
                and (tick.get("version") or "") == receipt.get("version")):
            tick.update(handled=True, handledBy=job.get("id"))
    return result


def drop_superseded_approvals(videos: list[dict]) -> None:
    """A newer cut waiting for Ben's watch outranks an OK on an older version of the same card.

    16 Dec 2026: Dambusters v11 waited for Ben while the withdrawn v08 OK (J5515) still rode on the card as
    "approved". Only the approval metadata goes; the original check stays as evidence, and Ben's OK on the
    new version approves it as usual.
    """
    for card in videos:
        approved = card.get("approved") or {}
        if not approved or card.get("lane") != "ready" or card.get("readyFor") != "Ben":
            continue
        asked = str((card.get("ask") or {}).get("version") or card.get("version") or "")
        if asked and approved.get("version") and str(approved["version"]) != asked:
            card.pop("approved", None)
            card["flags"] = [f for f in card.get("flags") or [] if f.get("kind") != "approved"]


def enforce_approval_holds(videos: list[dict], overrides: dict) -> None:
    """Explicit changes holds survive every ask/approval overlay and job retention window.

    Keep the original board check and queue approval as audit evidence. A hold is
    cleared explicitly in the overrides, never by another stale OK or delivering
    job. Actual live/scheduled readbacks still describe YouTube truthfully.
    """
    lanes = overrides.get("lanes") or {}
    for card in videos:
        names = [card["key"], *(card.get("aliases") or [])]
        held = next((name for name in names if lanes.get(name) == "changes"), None)
        if not held:
            continue
        card["approvalHold"] = {"card": held, "lane": "changes"}
        card.pop("approved", None)
        yt = card.get("youtube") or {}
        delivered = yt.get("state") == "live" or (
            yt.get("state") == "scheduled" and bool(yt.get("publishAt")))
        card.update(lane="done" if delivered else "changes", readyFor="",
                    waitingOn="YouTube" if delivered else "worker", collapsed=False,
                    okNote="", line=on_youtube_text(yt) if delivered else
                    "Changes requested; approval is on hold. A fresh review is required.")
        card["flags"] = [f for f in card.get("flags") or []
                         if f.get("kind") not in ("approved", "deadline", "nofile")]


def build_videos(
    *,
    briefs: dict,
    jobs: list[dict],
    checks: dict,
    watch: dict | None = None,
    uploads: dict | None = None,
    overrides: dict | None = None,
    now: datetime | None = None,
    public: dict | None = None,
    titles: dict | None = None,
    asks: list[dict] | None = None,
    approved: list[dict] | None = None,
    alljobs: list[dict] | None = None,
    files: dict | None = None,
    scheduled_titles: dict | None = None,
    scheduled_slots: dict | None = None,
    documents: dict | None = None,
    youtube_states: dict | None = None,
    **by_slug,
) -> dict:
    """Return {updatedAt, lanes, videos} for board/tracker.

    `documents` is {slug: that channel's film document} (see `film_rows`). A caller may also pass each one as a
    keyword named by the channel's slug, as every caller did when there were two channels. A channel given no
    document is read from its own checkout through channel_films."""
    checks = handled_checks(checks, alljobs or jobs)
    documents = dict(documents or {})
    for slug, doc in by_slug.items():
        if slug not in channels.slugs():
            raise TypeError(f"build_videos() got an unexpected keyword argument {slug!r}")
        documents[slug] = doc
    now = now or datetime.now(timezone.utc)
    overrides = overrides if overrides is not None else load_overrides()
    watch = watch or {}
    # Tests that pass their own uploads index get no live UPLOADS.json file match unless they pass `files` too.
    files = files if files is not None else (upload_files() if uploads is None else {})
    uploads = uploads if uploads is not None else uploads_index()
    vid_keys: dict = {}
    for key, rows in uploads.items():
        for r in rows:
            if r.get("videoId"):
                vid_keys[r["videoId"]] = key.split(":S:")[0]
    for slug, doc in documents.items():
        for f in film_rows(slug, doc):
            vid = (f["release"] or f["upload"] or {}).get("videoId")
            if vid and re.fullmatch(r"\d{3}", f["num"]):
                vid_keys.setdefault(vid, f"{channels.label(slug)}:{f['num']}")
    for key, vid in ((overrides.get("youtube") or {}) if overrides else {}).items():
        vid_keys.setdefault(vid, key)
    by_jobs = job_index(jobs, overrides, vid_keys)
    held = frozenset(j.get("id") for j in (alljobs or jobs) if j.get("status") == "blocked")
    film_lanes = (overrides.get("lanes") or {}) if overrides else {}
    if scheduled_titles is None:   # tests that pass their own `public` get no live snapshot titles either
        scheduled_titles = snapshot_titles() if public is None else {}
    if scheduled_slots is None:
        scheduled_slots = snapshot_slots() if public is None else {}
    if youtube_states is None:   # live builds only; tests pass their own states (or none)
        youtube_states = snapshot_states() if public is None else {}
    if public is None:
        public, public_at = public_index()
    else:
        public_at = ""
    given = titles           # a caller's own folder titles (tests) are the films of the channel that names none

    def folder_names(slug: str) -> dict:
        """A film's title from its folder's name, for a channel whose films are on this machine: read in that
        channel's own checkout, which is the studio's root only while that channel is its home."""
        if given is not None:
            return given if slug == channels.default() else {}
        base = channels.checkout(slug)
        return folder_titles(base) if base else {}

    yt_force = dict((overrides.get("youtube") or {}) if overrides else {})
    used: set = set()  # public video ids already on a card
    for rows in uploads.values():
        for r in rows:
            used.add(r.get("videoId"))
    used.update(yt_force.values())

    def long_hit(key: str, channel: str, title: str, upload_rows: list) -> str:
        """Public video id for a long, from overrides, its upload row, or a title match."""
        if key in yt_force:
            return yt_force[key] if yt_force[key] in public else ""
        for r in upload_rows:
            if r.get("videoId") in public:
                return r["videoId"]
        vid = match_public_long(title, channel, public, used)
        if vid:
            used.add(vid)
        return vid

    videos = []

    # --- Longs: every channel in channels/*/channel.json (docs/MULTI_CHANNEL_PLAN.md phase 1) ---
    # A channel whose film document the caller passed comes from that document; any other channel is read from its
    # own checkout through channel_films, so a channel added by its folder gets cards with no change here.
    def long_rows(slug: str):
        """(num, title, air, release, upload_rows, use_public_title) per long film of one channel."""
        label = channels.label(slug)
        if slug in documents:
            own = folder_names(slug)
            for f in film_rows(slug, documents[slug]):
                num, rows = f["num"], uploads.get(f"{label}:{f['num']}")
                if f["status_files"]:
                    yield num, f["title"] or own.get(num) or "", f["air"], f["release"], rows or [], True
                else:
                    # The pipeline document's own upload read-back, attached by kanban_snapshot.attach_pipeline_uploads.
                    yield num, f["title"], f["air"], None, rows or ([{"file": "", **f["upload"]}] if f["upload"] else []), False
        else:
            try:
                rows = channel_films.films(slug)
            except Exception:  # noqa: BLE001  (a channel whose checkout isn't here yet shows nothing, never breaks the board)
                rows = []
            for f in rows:
                yield f["id"], f["title"], f["air"], None, uploads.get(f["key"]) or [], True

    for slug in channels.slugs():
        label = channels.label(slug)
        for num, title, air, release, rows, use_public_title in long_rows(slug):
            if not re.fullmatch(r"\d{3}", num):
                continue
            key = f"{label}:{num}"
            hit = long_hit(key, label, title, rows)
            if hit and use_public_title:
                title = public[hit]["title"]  # what viewers actually see (021 was retitled on YouTube)
            videos.append(_card(
                key=key, channel=label, number=num, title=title,
                vtype="long", air=air, brief=briefs.get(key) or {},
                release=release, upload_rows=rows,
                jobs=by_jobs.get(key) or [], check=checks.get(check_id(key)),
                watch=watch.get(key), override_lane=film_lanes.get(key), now=now,
                public_vid=hit, public=public, public_at=public_at, held=held,
            ))

    # --- Shorts from UPLOADS (each Short its own card) ---
    for key, rows in uploads.items():
        if ":S:" not in key:
            continue
        meta = rows[0]
        if meta.get("supersededBy"):
            continue  # a swap's old copy (Private, unscheduled): only the new copy holds the slot on the board
        num = meta["film"]
        vid = meta["videoId"]
        label = key.split(":", 1)[0]
        parent = f"{label}:{num}"
        parent_title = next((v["title"] for v in videos if v["key"] == parent), f"{num}")
        title = ((public.get(vid) or {}).get("title") or scheduled_titles.get(vid) or short_title_from_path(meta)
                 or (f"Short · {parent_title}" if parent_title != num else "Short"))
        skey = f"{label}:{num}:S:{vid}"
        # Attach jobs that mention this Short id or the parent film's Shorts work
        sjobs = list(by_jobs.get(skey) or [])
        for j in by_jobs.get(parent) or []:
            blob = (j.get("title") or "") + (j.get("body") or "")
            if re.search(r"\bShorts?\b", blob, re.I) and vid in blob:
                sjobs.append(j)
        videos.append(_card(
            key=skey, channel=label, number=num, title=title,
            vtype="short", air="", brief={},
            release=None, upload_rows=[meta],
            jobs=sjobs, check=None,  # Ben's OK/changes attach to the long, not each Short
            watch=None, override_lane=film_lanes.get(skey), now=now,
            short_id=vid, parent=parent, public=public, public_at=public_at, held=held,
        ))

    # --- Shorts that belong to no film (standalone and dated-event Shorts): one card each, from the register ---
    for key, rows in uploads.items():
        meta = rows[0]
        vid = meta.get("videoId") or ""
        if meta.get("film") or not vid or key != lone_short_key(meta.get("channel") or "", vid):
            continue
        if meta.get("supersededBy"):
            continue  # a swap's old copy: only the new copy holds the slot on the board
        seen = public.get(vid) or {}
        videos.append(_card(
            key=key, channel=meta["channel"], number="",
            title=seen.get("title") or scheduled_titles.get(vid) or short_title_from_path(meta) or "Short",
            vtype="short", air=str(seen.get("publishedAt") or "")[:10], brief={},
            release=None, upload_rows=[meta],
            jobs=list(by_jobs.get(key) or []), check=None,
            watch=None, override_lane=film_lanes.get(key), now=now,
            short_id=vid, public=public, public_at=public_at, held=held,
        ))

    # --- Planned Shorts for upcoming longs (Videos → Backlog; Ben, 7 Nov 2026) ---
    # HOS: 4 per long; Orbit: 2 per new upcoming long (dated or not). No YouTube ids, no production start.
    add_planned_shorts(
        videos, uploads=uploads, film_lanes=film_lanes, now=now,
        public=public, public_at=public_at, held=held,
    )

    # --- Standalone / extraWatch Shorts (HOS S1…) ---
    # Forced long ids (overrides.youtube) for films with no pipeline/status row, e.g. HOS 001–003 (aired before PIPELINE).
    have = {v["key"] for v in videos}
    for key, vid in yt_force.items():
        if key in have or vid not in public:
            continue
        ch, num = key.split(":", 1)
        videos.append(_card(
            key=key, channel=ch, number=num, title=public[vid]["title"], vtype="long",
            air=public[vid]["publishedAt"][:10], brief={}, release=None, upload_rows=[], jobs=[],
            check=None, watch=None, override_lane=film_lanes.get(key), now=now,
            public_vid=vid, public=public, public_at=public_at,
        ))
    # Every other public video (Shorts and longs the repo has no record of): its own Done card, deduped by id.
    on_cards = {(v.get("youtube") or {}).get("videoId") for v in videos}
    for vid, p in sorted(public.items(), key=lambda kv: kv[1]["publishedAt"]):
        if vid in on_cards:
            continue
        vtype = "short" if p["format"] == "short" else "long"
        key = f"{p['channel']}:YT:{vid}"
        videos.append(_card(
            key=key, channel=p["channel"], number="", title=p["title"], vtype=vtype,
            air=p["publishedAt"][:10], brief={}, release=None, upload_rows=[], jobs=[],
            check=None, watch=None, override_lane=film_lanes.get(key), now=now,
            short_id=vid if vtype == "short" else "", public_vid=vid, public=public, public_at=public_at,
        ))

    # Collapse old public Done items for the page (keep data; mark collapsed)
    cutoff = now - timedelta(days=DONE_PUBLIC_DAYS)
    for v in videos:
        if v["lane"] != "done":
            continue
        yt = v.get("youtube") or {}
        if yt.get("state") == "live":
            pub = _parse_iso(yt.get("publishAt")) or _parse_iso(v.get("air"))
            v["collapsed"] = bool(pub and pub < cutoff)
        else:
            v["collapsed"] = False

    # Jobs waiting on Ben (awaits_ben on the job): their cards go to Ready for OK, soonest deadline first.
    add_asks(videos, asks or [], checks, now, files)
    # Cuts Ben OK'd, still on their way (approved_from on the delivering job), then nothing but Ben's asks stays in Ready.
    add_approved(videos, approved or [], {j.get("id"): j for j in (alljobs or jobs)}, now, files)
    settle_ready(videos, now)
    film_air = {f"{channels.label(slug)}:{f['num']}": str(f.get("air") or "")[:10]
                for slug, doc in documents.items() for f in film_rows(slug, doc)
                if re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(f.get("air") or "")[:10])}
    overlay_youtube_truth(videos, youtube_states, film_air)
    settle_on_youtube(videos, files, now)
    enforce_approval_holds(videos, overrides)
    drop_superseded_approvals(videos)
    for video in videos:   # a swap's card takes the real title of the video in its slot (see snapshot_slots)
        real = title_from_slot(video, scheduled_slots) if ":OK:" in str(video.get("key") or "") else ""
        if real:
            video["workingTitle"], video["title"] = video.get("title") or "", real

    # Approval/ask overlays may carry an old project format too. Resolve the
    # recorded watch asset again without changing IDs, checks or workflow state.
    for video in videos:
        recorded_format = watch_format(video.get('watch'))
        if recorded_format and recorded_format != video.get('type') and not (video.get('youtube') or {}).get('videoId'):
            video.update(type=recorded_format, cutFormatCorrected=True)

    from uat_outlook import attach_all
    attach_all(videos, documents, alljobs or jobs, now)

    # Listing package status for Passed / Scheduled cards (Ben, 7 Nov 2026): what's missing, Ready to upload,
    # or a real Scheduled-for line — never invent a publishAt or YouTube id.
    try:
        import listing_package as listing_package
        for video in videos:
            yt = video.get("youtube") or {}
            public = yt.get("privacy") == "public" or yt.get("state") == "live"
            scheduled = (not public) and yt.get("state") == "scheduled" and bool(yt.get("publishAt") or yt.get("publishAtLondon"))
            if video.get("lane") == "approved" or scheduled:
                video["listing"] = listing_package.for_video(video, ROOT)
    except Exception:  # noqa: BLE001 — listing is display-only; never block the board
        pass

    # Retired cuts (9 Dec 2026, Ben: "100's left" while To do held only private duplicates and Shorts stopped on
    # purpose): a private copy kept only because YouTube videos are never deleted is not work. video_overrides.json
    # "retired" {key: reason} hides it from the lanes and counts; the reason stays on the card.
    retired = (overrides.get("retired") or {}) if overrides else {}
    for video in videos:
        if video["key"] in retired:
            video["retired"] = str(retired[video["key"]] or "retired")
    videos.sort(key=lambda v: (LANES.index(v["lane"]), 0 if v.get("ask") else 1, (v.get("ask") or {}).get("due") or "9999",
                               (v.get("approved") or {}).get("airs") or v.get("air") or "9999", v["key"]))
    counts = {lane: sum(1 for v in videos if v["lane"] == lane and not v.get("collapsed") and not v.get("retired"))
              for lane in LANES}
    return {
        "updatedAt": now.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z"),
        "lanes": [{"id": lane, "label": LANE_LABELS[lane], "count": counts[lane]} for lane in LANES],
        "videos": videos,
        "donePublicDays": DONE_PUBLIC_DAYS,
    }


def _card(
    *,
    key, channel, number, title, vtype, air, brief, release, upload_rows, jobs, check,
    watch, override_lane, now, short_id="", parent="", public_vid="", public=None, public_at="", held=frozenset(),
) -> dict:
    upload_meta = None
    if upload_rows:
        u = upload_rows[0]
        upload_meta = {
            "videoId": u.get("videoId"),
            "publishAt": u.get("publishAt") or "",
            "privacyStatus": u.get("privacyStatus") or "",
            "privacy": u.get("privacyStatus") or "",
        }
    youtube = youtube_state(release, upload_meta)
    # Prefer PACKAGE receipt over a bare UPLOADS row with no privacy
    if not youtube and release:
        youtube = youtube_state(release, None)
    # Real YouTube state wins: anything in the Channel Tracker's public read is Public (scheduled ones have aired).
    public = public or {}
    if youtube and youtube.get("videoId") in public:
        youtube = live_state(youtube["videoId"], public[youtube["videoId"]])
    elif not (youtube and youtube.get("videoId")) and public_vid and public_vid in public:
        youtube = live_state(public_vid, public[public_vid])
    stale_schedule = False
    if youtube and youtube.get("state") == "scheduled":
        when, read = _parse_iso(youtube.get("publishAt")), _parse_iso(public_at)
        stale_schedule = bool(when and read and when < read)
    # Older longs may lack a local receipt/UPLOADS row; trust the brief only when it says the film is public.
    if not youtube:
        blob = " ".join(str(brief.get(k) or "") for k in ("holdup", "line", "done"))
        if re.search(r"\b(it is public\.|live since|public on youtube)\b", blob, re.I):
            if not (brief.get("you") or "").strip() and not jobs:
                youtube = {"state": "live", "videoId": "", "publishAt": air or "", "privacy": "public",
                           "url": "", "publishAtLondon": ""}

    lane = derive_lane(youtube=youtube, check=check, jobs=jobs, brief=brief, override_lane=override_lane)
    # Ready for OK means a cut Ben can play now (Ben, 25 Oct 00:03: "if I'm to UAT these videos I need a button to play").
    # A future "your final OK on <date>" with nothing to watch yet is still work in progress, not ready.
    no_cut = lane == "ready" and not (watch and watch.get("url")) and override_lane != "ready"
    if no_cut:
        lane = "progress" if jobs else "upcoming"

    notes = notes_from_check(check) if check and check.get("verdict") == "change" else []
    if not notes:
        for j in jobs:
            notes = notes_from_job(j)
            if notes:
                break
    # Tick notes off when the Ben-changes job for this round is done (no live changes job).
    change_jobs_live = [j for j in jobs if is_ben_changes_job(j)]
    if notes and not change_jobs_live and lane in ("ready", "done", "progress"):
        notes = [{**n, "done": True} for n in notes]

    version = ""
    if check and check.get("version"):
        version = str(check["version"])
    if not version and brief.get("you"):
        version = version_of(brief["you"])
    if not version and watch and watch.get("version"):
        version = str(watch["version"])  # the cut under review, never a script/Shorts version from a job title
    if not version and youtube:
        version = version_of(str((upload_rows or [{}])[0].get("file") or ""))

    working = active_jobs(jobs, held) if lane == "done" and youtube and override_lane not in LANES else []
    if working:
        lane = "progress"
    who, line = waiting_on(lane, check, jobs, brief, youtube)
    if working:
        who, line = working_line(youtube, working)
    if no_cut:
        # Outside Ready for OK / Changes the card never asks Ben for anything (Ben, 25 Oct 01:00).
        due = brief.get("youShort") or brief.get("you") or ""
        m = re.search(r"\b(?:Mon|Tue|Wed|Thu|Fri|Sat|Sun)[a-z]*\s+\d{1,2}\s+[A-Z][a-z]{2}", due)
        line = "No cut to watch yet. Nothing needed from you now" + (f"; review planned {m.group(0)}" if m else "") + "."
        blocked = next((j for j in jobs if j.get("status") == "blocked"), None)
        if blocked:
            line += f" Held up: {(blocked.get('title') or '')[:90]}."
    if stale_schedule:
        line = (f"Was scheduled {youtube.get('publishAtLondon')}, but not Public in the last YouTube read "
                f"({london_slot(public_at)}). Check Studio.")
    # Ready for OK: label Ben vs Chief clearly
    ready_for = ""
    if lane == "ready":
        if check and check.get("verdict") == "ok" and not check.get("handled"):
            ready_for = "Chief"
        elif any(j.get("status") == "blocked" and re.search(r"Chief", (j.get("title") or "") + (j.get("body") or ""), re.I) for j in jobs):
            ready_for = "Chief"
        else:
            ready_for = "Ben"

    flags = flags_for(key=key, lane=lane, check=check, jobs=jobs, brief=brief, now=now)
    ok_note = ok_note_for(lane, check)

    air_text = ""
    if air:
        try:
            d = datetime.strptime(air[:10], "%Y-%m-%d").replace(tzinfo=LONDON)
            # Longs default 18:00 London Sundays; Shorts 11:30 — keep date only unless publishAt known
            air_text = d.strftime("%a %d %b").replace(" 0", " ")
        except ValueError:
            air_text = air
    if youtube and youtube.get("publishAtLondon"):
        air_text = youtube["publishAtLondon"]

    recorded_format = watch_format(watch)
    corrected_format = bool(recorded_format and recorded_format != vtype and not (youtube or {}).get('videoId'))
    if corrected_format:
        vtype = recorded_format

    return {
        "key": key,
        "checkId": check_id(key.split(":S:")[0] if ":S:" in key else key),
        "channel": channel,
        "number": number,
        "title": title,
        "type": vtype,
        **({"cutFormatCorrected": True} if corrected_format else {}),
        "version": version,
        "air": air,
        "airText": air_text,
        "lane": lane,
        "line": line,
        "waitingOn": who,
        "readyFor": ready_for,
        "notes": notes,
        **({"pastNotes": history} if (history := past_notes((check, (watch or {}).get("version") or version))) else {}),
        "flags": flags,
        "okNote": ok_note,
        "youtube": youtube,
        "watch": watch,
        "jobs": [{"id": j.get("id"), "status": j.get("status"), "title": (j.get("title") or "")[:120],
                  "by": j.get("by") or "", "kind": j.get("kind") or "",
                  **{k:j.get(k) for k in ("remaining_action","hold","after","result","eta","progress","stage","claimedAt")} } for j in jobs],
        "check": ({"verdict": check.get("verdict"), "version": check.get("version"), "at": check.get("at"),
                   "handled": bool(check.get("handled"))} if check else None),
        "shortId": short_id,
        "parent": parent,
        "collapsed": False,
        "working": bool(working),
    }


def build_from_docs(docs: dict, checks: dict | None = None, overrides: dict | None = None) -> dict:
    """Build tracker from board section docs (one section per channel, keyed by its slug, plus briefs) + checks."""
    documents = {}
    for slug in channels.slugs():
        section = docs.get(slug)
        if section is None:
            continue   # no section on the board for this channel: build_videos reads its checkout
        if channels.pipeline(slug).get("kind") == "pipeline_json":
            doc = (section or {}).get("pipeline") or section or {}
            documents[slug] = doc if "films" in doc else {"films": []}
        else:
            documents[slug] = (section or {}).get("films") or []
    briefs_doc = docs.get("briefs") or {}
    films = briefs_doc.get("films") or briefs_doc
    # Attach extraWatch for Shorts cards if present
    if isinstance(briefs_doc, dict) and briefs_doc.get("extraWatch"):
        films = dict(films)
        films["_extraWatch"] = briefs_doc["extraWatch"]
    live_jobs = (docs.get(channels.queue_key()) or {}).get("jobs") or []   # the studio's queue, as the board carries it
    all_jobs = list(live_jobs)
    # Prefer full queue when available (live jobs only lack done ones; enough for lanes)
    qpath = ROOT / "jobs" / "queue.json"
    if qpath.exists():
        try:
            all_jobs = queue_store.load(qpath)["jobs"]
            live_jobs = [j for j in all_jobs if j.get("status") in LIVE_STATUSES]
        except (OSError, ValueError, KeyError):
            pass
    # The snapshot resolved each awaits_ben entry's Play link (signed) into briefs.json "asks"; without it (tests,
    # elsewhere) fall back to the queue's entries with no link.
    asks = briefs_doc.get("asks") if isinstance(briefs_doc, dict) and isinstance(briefs_doc.get("asks"), list) else None
    if asks is None and qpath.exists():
        try:
            asks = ask_entries(queue_store.load(qpath)["jobs"])
        except (OSError, ValueError, KeyError):
            asks = []
    # Approved, on its way: the queue is the truth for each job's state (it moves every minute); the snapshot's copy
    # in briefs.json only adds the Play links.
    links = {e.get("id"): e.get("watch") for e in (briefs_doc.get("approved") or [])} if isinstance(briefs_doc, dict) else {}
    approved = approved_entries(all_jobs)
    for e in approved:
        e["watch"] = links.get(e["id"])
    doc = build_videos(
        documents=documents,
        briefs=films,
        jobs=live_jobs,
        checks=checks or {},
        watch=briefs_doc.get("watch") or {},
        overrides=overrides,
        asks=asks or [],
        approved=approved,
        alljobs=all_jobs,
    )
    doc["firstDay"] = first_day(all_jobs)
    return doc


def first_day(all_jobs: list[dict], now: datetime | None = None) -> list[dict]:
    """The board's First day panel: how each video that has just gone live started, from `launch_check.panel` (Ben,
    10 Nov 2026: "learn from our failures"). The verdicts were only on the thread and in the record files; this
    puts them where Ben looks. A failure here must never cost the board its videos, so it yields an empty panel."""
    try:
        import launch_check
        return launch_check.panel(now or datetime.now(timezone.utc), {"jobs": all_jobs})
    except Exception as e:  # noqa: BLE001
        print(f"first-day panel not built: {e}", file=sys.stderr)
        return []


if __name__ == "__main__":
    # A look at what the board would show, built from each channel's checkout on this machine.
    #   python3 scripts/video_tracker.py            lane counts
    #   python3 scripts/video_tracker.py 028 029    also the cards of those film numbers
    import sys
    checks = {}
    try:
        import urllib.request
        request = urllib.request.Request(read_url() + "/api/checks", headers={"User-Agent": "studio-kanban video_tracker"})
        with urllib.request.urlopen(request, timeout=15) as r:
            checks = json.loads(r.read().decode()).get("checks") or {}
    except Exception as e:
        print(f"checks not read: {e}", file=sys.stderr)
    documents = {}
    for slug in channels.slugs():
        base, kept = channels.checkout(slug), channels.pipeline(slug)
        if not base or not kept.get("path"):
            continue   # not checked out here: build_videos asks channel_films, which shows nothing for it
        if kept["kind"] == "pipeline_json":
            documents[slug] = json.loads((base / kept["path"]).read_text())
            continue
        films = [json.loads(path.read_text()) for path in sorted(base.glob(kept["path"]))]
        from kanban_snapshot import release_record
        for film in films:          # upload receipts are read from the channel's own checkout, as the snapshot does
            rec = release_record(str(film.get("film", "")), base)
            if rec:
                film["release"] = rec
        documents[slug] = films
    briefs = json.loads(channels.studio_records("kanban", "film_briefs.json").read_text())["films"]
    jobs = queue_store.load(ROOT / "jobs" / "queue.json")["jobs"]
    doc = build_videos(documents=documents, briefs=briefs, jobs=jobs, checks=checks)
    print(", ".join(f"{lane['label']} {lane['count']}" for lane in doc["lanes"]))
    for v in doc["videos"]:
        if v["number"] and v["number"] in sys.argv[1:]:
            print(f"{v['key']:20} lane={v['lane']:10} wait={v['waitingOn']:8} flags={[f['text'] for f in v['flags']]} notes={len(v['notes'])} · {v['line'][:70]}")
