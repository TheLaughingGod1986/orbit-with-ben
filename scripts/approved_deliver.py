#!/usr/bin/env python3
"""Enqueue/unblock Studio upload (or Buffer social) jobs for Passed films with a complete listing package.

Ben, 7 Nov 2026: once Ben OK'd a cut (Passed) and title/thumbnail/description/tags are set, create or unblock a
normal Studio upload job so the Mac mini worker uploads Private + publishAt in the locked cadence. Social-only
clips use Buffer. This cloud agent never uploads, never invents YouTube ids, never turns a swap into a silent
new upload, and never reuses TtgHNLXfDSs or k9pXeeJvLpc as destinations.

  python3 scripts/approved_deliver.py            # dry-run
  python3 scripts/approved_deliver.py --apply --git
"""
from __future__ import annotations

import queue_store

import argparse
import datetime as dt
import json
import re
import sys
from urllib.parse import quote
from pathlib import Path
from zoneinfo import ZoneInfo

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))

import channels  # noqa: E402
import jobs as J  # noqa: E402
import listing_package as lp  # noqa: E402
import video_tracker as vt  # noqa: E402

LONDON = ZoneInfo("Europe/London")
BANNED_REUSE_IDS = frozenset({"TtgHNLXfDSs", "k9pXeeJvLpc"})
SWAP_RE = re.compile(r"\bswap\b", re.I)
# A job that uploads, posts or swaps. "Upload package" is the listing a cut carries to Ben's watch, not an upload.
UPLOAD_WORD_RE = re.compile(r"\b(?:upload(?!\s+packages?\b)|buffer|swap)", re.I)
LISTING_HOLD_RE = re.compile(r"listing|title|thumbnail|description|tags|package incomplete|needs title", re.I)
# Locked cadence (Ben, 7 Nov 2026): each channel's own slots, in its studio/channel.json (`cadence`, read by
# channels.cadence). Until 11 Nov 2026 the table was here, keyed by the two channels' labels.


def default_label() -> str:
    """The label of the channel a card or a call that names none belongs to."""
    return channels.label(channels.default())


def slug_of(label: str) -> str:
    """The channel a card's label belongs to ('' when no channel has it)."""
    try:
        return channels.get(label)["slug"] if label else ""
    except KeyError:
        return ""


def cadence_slots(label: str, kind: str) -> list:
    """The (weekday, hour, minute) slots a channel fills for longs or Shorts. A label no channel has, or a channel
    that names no cadence, uses the default channel's; a kind with no slots uses the default channel's long slots."""
    default = channels.cadence(channels.default())
    own = channels.cadence(slug_of(label)) if slug_of(label) else {}
    return (own or default).get(kind) or default.get("long") or []


def now_utc() -> dt.datetime:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0)


def is_public(v: dict) -> bool:
    yt = v.get("youtube") or {}
    return yt.get("privacy") == "public" or yt.get("state") == "live"


def is_scheduled(v: dict) -> bool:
    yt = v.get("youtube") or {}
    return (not is_public(v)) and yt.get("state") == "scheduled" and bool(yt.get("publishAt") or yt.get("publishAtLondon"))


def is_uploaded(v: dict) -> bool:
    """Already has a YouTube id in uploaded/scheduled/live state — never invent a second upload."""
    yt = v.get("youtube") or {}
    vid = yt.get("videoId") or ""
    if not vid:
        return False
    return yt.get("state") in ("scheduled", "live", "uploaded") or is_public(v) or is_scheduled(v)


def london_day(at: str) -> str:
    """YYYY-MM-DD in London from an ISO publishAt, or '' if unparseable. Never invents a day."""
    if not at:
        return ""
    try:
        when = dt.datetime.fromisoformat(str(at).replace("Z", "+00:00")).astimezone(LONDON)
    except ValueError:
        return ""
    return when.date().isoformat()


def short_identity(v: dict) -> str:
    """Real Short identity when known: shortId, YouTube id, or the `:S:<id>` key suffix.

    Empty means this card is not yet tied to a specific uploaded Short (an approved/OK or
    planned Short). Two Shorts of the same film with empty identity are different cuts —
    never collapse them to the film number alone (Orbit ships 2+ Shorts per long).
    """
    sid = str(v.get("shortId") or "").strip()
    if sid:
        return sid
    yt = str(((v.get("youtube") or {}).get("videoId") or "")).strip()
    if yt:
        return yt
    key = str(v.get("key") or "")
    m = re.search(r":S:([A-Za-z0-9_-]+)$", key)
    return m.group(1) if m else ""


def same_cut_identity(a: dict, b: dict) -> bool:
    """True only for the same cut: one long per film, or the same Short identity.

    Shorts of the same film are different cuts unless they share a real Short identity
    (same shortId / YouTube id / `:S:` key) or the exact same card key.
    """
    if str(a.get("channel") or "").upper() != str(b.get("channel") or "").upper():
        return False
    if (a.get("type") == "short") != (b.get("type") == "short"):
        return False
    na, nb = str(a.get("number") or ""), str(b.get("number") or "")
    if a.get("type") == "short":
        ka, kb = str(a.get("key") or ""), str(b.get("key") or "")
        if ka and kb and ka == kb:
            return True
        sa, sb = short_identity(a), short_identity(b)
        if sa and sb:
            return sa == sb
        # No shared Short identity → different Shorts (even with the same film number).
        return False
    if na and nb and na != nb:
        return False
    return bool(na and nb and na == nb)


def already_delivered(video: dict, videos: list[dict]) -> str:
    """Why this Passed cut must not get another upload, or '' if clear."""
    yt = video.get("youtube") or {}
    vid = yt.get("videoId") or ""
    if vid in BANNED_REUSE_IDS:
        return f"Banned reuse id {vid}"
    if is_public(video) or is_scheduled(video) or is_uploaded(video):
        return "Already on YouTube"
    for other in videos:
        if other is video or other.get("key") == video.get("key"):
            continue
        if not same_cut_identity(video, other):
            continue
        oyt = other.get("youtube") or {}
        oid = oyt.get("videoId") or ""
        if oid in BANNED_REUSE_IDS:
            return f"Banned reuse id {oid}"
        if is_public(other) or is_scheduled(other) or is_uploaded(other):
            return f"Already on YouTube as {other.get('key')}"
    return ""


def is_swap(job: dict | None, video: dict | None = None) -> bool:
    bits = []
    if job:
        bits += [job.get("title") or "", job.get("body") or "", ((job.get("approved_from") or {}).get("what") or "")]
    if video:
        bits += [((video.get("approved") or {}).get("what") or ""), video.get("title") or ""]
    text = re.sub(r"\b(?:do not|never|don't)\s+swap\b", "", " ".join(bits), flags=re.I)
    return bool(SWAP_RE.search(text))


def parent_long_public(video: dict, videos: list[dict]) -> bool:
    """House rule: social that accompanies a long waits until that long is public."""
    parent = str(video.get("parent") or "")
    if parent:
        for v in videos:
            if v.get("key") == parent:
                return is_public(v)
        return False
    # A long's own social posts wait on itself.
    if video.get("type") == "long":
        return is_public(video)
    # Short without a named parent: allow only when no parent key is required / unknown.
    return True


def parent_long(video: dict, videos: list[dict]) -> dict | None:
    """The long a Short belongs to: its named `parent` card, else its own channel's long with the film number its
    number starts with ("008 Short s04" is HOS 008's). None for a long, or when that long has no card."""
    if video.get("type") != "short":
        return None
    key = str(video.get("parent") or "")
    if key:
        return next((v for v in videos if v.get("key") == key), None)
    m = re.match(r"(\d{3}|[A-Z]\d{2})\b", str(video.get("number") or ""))
    if not m:
        return None
    ch = str(video.get("channel") or default_label()).upper()
    longs = [v for v in videos if v.get("type") != "short" and str(v.get("number") or "") == m.group(1)
             and str(v.get("channel") or default_label()).upper() == ch]
    return next((v for v in longs if (v.get("youtube") or {}).get("videoId")), longs[0] if longs else None)


def short_floor(video: dict, videos: list[dict], now: dt.datetime) -> tuple[dt.datetime, str]:
    """The earliest a Short may be slotted (house rule: its long goes out first) and, when the long is not on YouTube
    yet, the line its delivery job carries instead. A long, or a Short whose long is public or unknown, plans from now."""
    parent = parent_long(video, videos)
    if not parent or is_public(parent):
        return now, ""
    when = vt._parse_iso((parent.get("youtube") or {}).get("publishAt")) if is_scheduled(parent) else None
    if when:
        return max(now, when), ""
    return now, (f"\nIts long ({parent.get('key')}) is not on YouTube yet: build the package now, then schedule this "
                 f"Short after the long's publish time; if the long has none yet, block 'waiting for {parent.get('key')} "
                 "to be scheduled'.")


# A channel whose checkout is not on this machine has no package to read here.
NO_CHECKOUT = Path("/nonexistent/channel-checkout")


def listing_root(slug: str, root: Path) -> Path:
    """Where a card's listing package lives: its own channel's checkout, never the default channel's film with the
    same number (HOS 008's Shorts are not Orbit 008's)."""
    if not slug or slug == channels.default():
        return root
    return channels.checkout(slug) or NO_CHECKOUT


def _uploads_publish_days(path: Path, *, channel: str, want_short: bool, from_day: dt.date) -> set[str]:
    """London days booked in one UPLOADS.json for this channel and long/short kind."""
    out: set[str] = set()
    try:
        vids = json.loads(path.read_text()).get("videos", {})
    except (OSError, ValueError, AttributeError):
        return out
    for meta in vids.values():
        if not isinstance(meta, dict) or meta.get("retired"):
            continue
        kind = meta.get("kind") or "long"
        is_short = kind == "short"
        if is_short != want_short:
            continue
        # OWB UPLOADS rows are OWB; HOS UPLOADS may set channel or live under HOS checkout.
        row_ch = str(meta.get("channel") or channel).upper()
        if row_ch != channel:
            continue
        day = london_day(meta.get("publishAt") or "")
        if day and day >= from_day.isoformat():
            out.add(day)
    return out


def taken_cadence_days(videos: list[dict], channel: str, vtype: str, from_day: dt.date,
                       *, root: Path | None = None) -> set[str]:
    """London YYYY-MM-DD that already have a Short (or long) scheduled or public on this channel.

    Reads tracker cards plus the channel's own UPLOADS.json so empty stubs cannot hide a booked Monday 11:30
    or Sunday 18:00. Fill gaps only; never invent ids.
    """
    ch = (channel or default_label()).upper()
    want_short = vtype == "short"
    out: set[str] = set()
    for v in videos:
        if str(v.get("channel") or "").upper() != ch:
            continue
        if (v.get("type") == "short") != want_short:
            continue
        yt = v.get("youtube") or {}
        day = london_day(yt.get("publishAt") or "")
        if not day and is_public(v) and v.get("air"):
            day = str(v.get("air"))[:10]
        if day and day >= from_day.isoformat():
            out.add(day)
    try:  # the channel's own register of uploads: `root` for the default channel, its own checkout for any other
        slug = slug_of(ch)
        base = (root or ROOT) if slug == channels.default() else channels.repo_path(slug) if slug else None
        uploads = base / "00_Brand" / "Channel-Setup" / "social" / "UPLOADS.json" if base else None
        if uploads and uploads.is_file():
            out |= _uploads_publish_days(uploads, channel=ch, want_short=want_short, from_day=from_day)
        if want_short:
            out |= _shorts_release_days(channels.checkout(slug) if slug and slug != channels.default() else (root or ROOT),
                                        from_day)
    except Exception:  # noqa: BLE001
        pass
    return out


def _shorts_release_days(base: Path | None, from_day: dt.date) -> set[str]:
    """London days of the Shorts a channel records per film in 10_Shorts/SHORTS_RELEASE.json (HOS does). Its upload
    register carries no publish time, and a Short whose board card is not tied to its upload is otherwise invisible
    (26 Nov 2026: Franklin Short A, Fri 27 Nov 11:30, would have been double-booked)."""
    out: set[str] = set()
    for path in sorted(base.glob("02_Video-Projects/*/10_Shorts/SHORTS_RELEASE.json")) if base else []:
        try:
            shorts = json.loads(path.read_text()).get("shorts") or []
        except (OSError, ValueError, AttributeError):
            continue
        for s in shorts:
            day = london_day(str((s or {}).get("airDate") or "")) if isinstance(s, dict) and s.get("id") else ""
            if day and day >= from_day.isoformat():
                out.add(day)
    return out


# Back-compat name used by older tests/callers.
def taken_short_days(videos: list[dict], channel: str, from_day: dt.date, *, root: Path | None = None) -> set[str]:
    return taken_cadence_days(videos, channel, "short", from_day, root=root)


def next_cadence_slot(channel: str, vtype: str, *, now: dt.datetime, taken_days: set[str] | None = None,
                     airs: str = "") -> str:
    """Next London cadence ISO (…Z) for a ready cut. Skips any London day already taken for this kind.

    A known `airs` is used only when that London day is free; otherwise the next free cadence slot wins.
    Never invents past dates or YouTube ids.
    """
    ch = (channel or default_label()).upper()
    kind = "short" if vtype == "short" else "long"
    slots = cadence_slots(ch, kind)
    local = now.astimezone(LONDON)
    taken = set(taken_days or set())
    if airs:
        raw = airs if airs.endswith("Z") or "+" in airs else airs
        day = london_day(raw if "T" in raw else raw)
        if not day:
            try:
                day = london_day(raw.replace(" ", "T") if "T" not in raw else raw)
            except Exception:  # noqa: BLE001
                day = ""
        # approved_from airs is usually already …Z
        if day and day not in taken:
            try:
                when = dt.datetime.fromisoformat(raw.replace("Z", "+00:00"))
                if when.tzinfo is None:
                    when = when.replace(tzinfo=dt.timezone.utc)
                if when > now:
                    return when.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
            except ValueError:
                pass
    for day_offset in range(0, 60):
        day = (local + dt.timedelta(days=day_offset)).date()
        wd = day.weekday()
        for slot_wd, hour, minute in slots:
            if slot_wd != wd:
                continue
            when = dt.datetime(day.year, day.month, day.day, hour, minute, tzinfo=LONDON)
            if when <= local:
                continue
            if day.isoformat() in taken:
                continue
            return when.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
    return ""


def delivery_jobs_for(video: dict, alljobs: list[dict]) -> list[dict]:
    """Live jobs that already deliver this Passed cut (upload / Buffer), excluding unrelated follow-ups."""
    appr = video.get("approved") or {}
    job_id = appr.get("job") or ""
    film = str(video.get("number") or "")
    key = video.get("key") or ""
    # A job-keyed card (WW2:ASK:J3542) also answers to the name its ask gave it (WW2:001-S1), which the upload job
    # names (25 Nov 2026: J3646 had delivered it for 17 h while the board still asked for an upload job).
    names = {key, *(video.get("aliases") or [])} - {""}
    out = []
    for j in alljobs:
        if j.get("status") not in ("open", "claimed", "blocked", "done"):
            continue
        # An approval card names its original watch/review job too. That is not an upload.
        text = " ".join(str(j.get(k) or "") for k in ("title", "action"))
        # 24 Nov 2026: upload jobs filed as `listing` (the Uranus and Pluto Shorts) and the swap a card names (Muons,
        # J2881) are delivery too; only review-type work is not. A job may list every card it delivers (`delivers`):
        # one upload job takes a long and its Shorts (HOS 008 with Shorts A and C in J3500).
        listed = bool(names & set(j.get("delivers") or []))
        delivery = j.get("stage") == "upload" or listed or (
            j.get("kind") not in ("review", "qa", "chief", "script", "facts")
            and bool(UPLOAD_WORD_RE.search(text)))
        if listed:
            out.append(j)
            continue
        # The job that asked Ben is delivery only while it can still deliver (a held job that reopens to upload, J0940),
        # when Ben's OK was linked onto it (approved_from) or it is a swap, or when it finished by reading an upload back. 27 Nov 2026: FOH 004-006's watch jobs ("edit, captions, three
        # thumbnails and upload package, to Ben's watch") were done before his OK and counted as their own uploads, so
        # nothing queued the uploads and no alert fired, four days before 004 airs.
        if job_id and j.get("id") == job_id and delivery and (
                j.get("status") != "done" or j.get("approved_from") or is_swap(j)
                or vt.READBACK_RE.search(str(j.get("result") or ""))):
            out.append(j)
            continue
        if is_swap(j):
            continue
        af = j.get("approved_from") if isinstance(j.get("approved_from"), dict) else {}
        if delivery and af and (af.get("card") in names or (
                video.get("type") != "short" and film and str(af.get("number")) == film
                and af.get("channel") == video.get("channel") and af.get("type") != "short"
                and af.get("version") == (appr.get("version") or video.get("version")))):
            out.append(j)
            continue
        if af.get("card") and af.get("card") not in names:
            continue  # Ben's OK on another card (27 Nov 2026: Short 004-S1's upload) is that card's delivery, not this one's.
        title = (j.get("title") or "") + " " + (j.get("body") or "")
        kind = j.get("kind") or ""
        if video.get("type") == "short" or channels.label_of_repo(j.get("repo")) != video.get("channel"):
            continue  # A film number alone never identifies a Short or a channel.
        # The film number must be in the job's own title, not just somewhere in a long brief (27 Nov 2026: J3254, the
        # channel's upload-path setup, mentions "005" and "v05" in its body and hid FOH 005's missing upload).
        if delivery and film and re.search(rf"\b{re.escape(film)}\b(?!-S)", j.get("title") or "") and (
                kind in ("studio",) or UPLOAD_WORD_RE.search(title)):
            # Prefer jobs that name this cut's version when known.
            ver = appr.get("version") or video.get("version") or ""
            if ver and ver not in title and j.get("id") != job_id:
                continue
            out.append(j)
    return out


def cancelled_ok_card(video: dict, alljobs: list[dict]) -> bool:
    """A synthetic :OK:<job> card (or cancelled approval card) whose delivery job the Chief cancelled must never respawn."""
    approved = video.get("approved") or {}
    if approved.get("state") == "cancelled" or approved.get("jobStatus") == "cancelled":
        return True
    key = str(video.get("key") or "")
    job_id = str(approved.get("job") or "")
    if ":OK:" in key and job_id:
        return any(j.get("id") == job_id and j.get("status") == "cancelled" for j in alljobs)
    return False


def waiting_approvals(videos: list[dict], alljobs: list[dict], *, now: dt.datetime) -> list[dict]:
    """Every Passed card without live delivery work, including its age (unknown stays unknown)."""
    out = []
    for v in passed_candidates(videos):
        # A finished delivery job counts as delivered: YouTube's read-back can lag the card (Muons, 24 Nov 2026).
        if cancelled_ok_card(v, alljobs) or already_delivered(v, videos) or any(
                j.get("status") in ("open", "claimed", "blocked", "done")
                for j in delivery_jobs_for(v, alljobs)):
            continue
        stamp = (v.get("check") or {}).get("at") or (v.get("approved") or {}).get("okAt")
        when = vt._parse_iso(stamp)
        hours = max(0, int((now - when).total_seconds() // 3600)) if when else None
        out.append({"key": v.get("key"), "title": v.get("title") or v.get("key"),
                    "ageHours": hours, "job": (v.get("approved") or {}).get("job") or "",
                    "destination": lp.destination_of(v)})
    return out


def approval_alerts(videos: list[dict], alljobs: list[dict], *, now: dt.datetime) -> list[dict]:
    # Each alert opens its own video's page (24 Nov 2026: "#videos" did nothing when Ben was already on Videos).
    return [{"id": "approval:" + str(v["key"]), "kind": "approval", "href": "#v=" + quote(str(v["key"]), safe=""),
             "message": f"Your OK on {v['title']} is waiting for "
                        f"{'a Buffer' if v.get('destination') == 'social' else 'an upload'} job, {v['ageHours']} h"}
            for v in waiting_approvals(videos, alljobs, now=now)
            if v["ageHours"] is not None and v["ageHours"] >= 12]


def passed_candidates(videos: list[dict]) -> list[dict]:
    """Tracker videos in Passed: Ben OK'd, not scheduled, not public."""
    out = []
    for v in videos:
        if is_public(v) or is_scheduled(v):
            continue
        if v.get("lane") != "approved":
            continue
        if v.get("readyFor") == "Ben":
            continue
        out.append(v)
    return out


def approval_link(video: dict) -> dict:
    approved, ask, tick = video.get("approved") or {}, video.get("ask") or {}, video.get("check") or {}
    return {"key": video.get("key"), "approved_job": ask.get("job") or approved.get("askJob") or approved.get("job") or "",
            "check_id": video.get("checkId") or vt.check_id(video.get("key") or ""),
            "check_at": tick.get("at") or approved.get("okAt") or "", "ask_file": ask.get("file") or "",
            "version": approved.get("version") or video.get("version") or "",
            "destination": lp.known_destination(video) or (video.get("listing") or {}).get("destination") or "youtube",
            "social": video.get("social") or approved.get("social") or {},
            "channel": video.get("channel") or default_label(), "type": video.get("type") or "long",
            "number": video.get("number") or "", "title": video.get("title") or ""}


def plan_actions(videos: list[dict], alljobs: list[dict], *, now: dt.datetime | None = None,
                 root: Path | None = None) -> list[dict]:
    """Dry plan of create/unblock actions. No queue writes."""
    now = now or now_utc()
    root = root or ROOT
    actions = []
    from_day = now.astimezone(LONDON).date()
    # Per channel+kind: days already booked (tracker + UPLOADS), grown as this plan assigns slots.
    taken_by: dict[tuple[str, str], set[str]] = {}

    def taken_for(channel: str, vtype: str) -> set[str]:
        key = (channel, vtype)
        if key not in taken_by:
            taken_by[key] = taken_cadence_days(videos, channel, vtype, from_day, root=root)
        return taken_by[key]

    for v in passed_candidates(videos):
        if cancelled_ok_card(v, alljobs):
            actions.append({"op": "skip", "key": v.get("key"),
                            "reason": "Chief cancelled this approval card's job"})
            continue
        slug = slug_of(str(v.get("channel") or default_label()))
        if slug and channels.get(slug).get("launch_state") == "prelaunch":
            actions.append({"op": "wait", "key": v.get("key"),
                            "reason": "Approved; waiting for YouTube connection"})
            continue
        listing = lp.for_video(v, listing_root(slug, root))
        dest = listing.get("destination") or "youtube"
        jobs = delivery_jobs_for(v, alljobs)
        # Ben's OK on a cut with no listing package used to wait here for a package nobody had been asked to make, until
        # the 12 h alert (26 Nov 2026: the Franklin and Titan Shorts). With no delivery work at all, one job now builds
        # the package and uploads; with some, it waits for that work as before.
        package = not listing.get("complete")
        if package and (dest == "social" or jobs or is_swap(None, v) or already_delivered(v, videos)):
            actions.append({"op": "wait", "key": v.get("key"), "reason": listing.get("status") or "Needs listing",
                            "missing": listing.get("missing") or []})
            continue
        if dest == "social" and not parent_long_public(v, videos):
            actions.append({"op": "wait", "key": v.get("key"),
                            "reason": "Social waits until the parent long is public"})
            continue
        # Never touch a swap path.
        if any(is_swap(j, v) for j in jobs) or is_swap(None, v):
            actions.append({"op": "skip", "key": v.get("key"), "reason": "Swap stays on its own path"})
            continue
        # Already on YouTube (this card or a sibling film/Short card) — no second upload; never retarget banned ids.
        why = already_delivered(v, videos)
        if why:
            actions.append({"op": "skip", "key": v.get("key"), "reason": why})
            continue
        live = [j for j in jobs if j.get("status") in ("open", "claimed", "blocked")]
        if live:
            j = live[0]
            if j.get("status") == "blocked" and LISTING_HOLD_RE.search(str(j.get("result") or "") + str((j.get("hold") or {}).get("condition") or "")):
                actions.append({"op": "unblock", "key": v.get("key"), "job": j["id"],
                                "reason": "Listing package complete", **approval_link(v), "destination": dest})
            elif (v.get("check") or {}).get("verdict") == "ok" and not (v.get("check") or {}).get("handled") and (
                    (j.get("board_ok") or {}).get("at") != (v.get("check") or {}).get("at")):
                actions.append({"op": "acknowledge", "job": j["id"], **approval_link(v), "destination": dest})
            else:
                actions.append({"op": "skip", "key": v.get("key"), "job": j["id"],
                                "reason": f"Delivery job already {j.get('status')}"})
            continue
        # A finished delivery job is delivery, as waiting_approvals counts it: YouTube's read-back can lag the card, and
        # a second upload of the same cut is never wanted.
        done = [j for j in jobs if j.get("status") == "done"]
        if done:
            actions.append({"op": "skip", "key": v.get("key"), "job": done[0]["id"],
                            "reason": f"Delivered by {done[0]['id']}; waiting for YouTube to read it back"})
            continue
        # Create a new delivery job.
        channel = str(v.get("channel") or default_label()).upper()
        vtype = "short" if v.get("type") == "short" else "long"
        airs = ((v.get("approved") or {}).get("airs") or "")
        taken = taken_for(channel, vtype)
        floor, long_note = short_floor(v, videos, now)
        slot = "" if dest == "social" else next_cadence_slot(channel, vtype, now=floor, taken_days=taken, airs=airs)
        if dest != "social" and not slot:
            actions.append({"op": "wait", "key": v.get("key"),
                            "reason": "No free cadence slot in the next 60 days"})
            continue
        if slot:
            day = london_day(slot)
            if day:
                taken.add(day)
        title_bit = (v.get("title") or listing.get("title") or v.get("key") or "")[:80]
        num = v.get("number") or ""
        ver = (v.get("approved") or {}).get("version") or v.get("version") or ""
        if dest == "social":
            title = f"{channel} {num} {vtype}: Buffer social for {title_bit}".strip()
            body = ("Deliver social-only posts through Buffer (Instagram / Facebook / YouTube Community"
                    + (f"; {channel} TikTok stays Buffer-only" if slug_of(channel) and channels.tiktok_by_buffer(slug_of(channel)) else "")
                    + "). Do not use the TikTok browser or API. Only after the parent long is public when that"
                    " house rule applies. Social caption and disclosure are ready. No YouTube upload or publishAt.")
            kind = "studio"
        elif package:
            when = f", {slot}" if slot else ""
            title = f"Package and upload {channel} {num} {vtype} {ver} ({title_bit}) Private{when}".strip()
            need = ", ".join(listing.get("missing") or lp.LISTING_FIELDS)
            ok_title = str(v.get("title") or "")
            body = (f"Ben OK'd this cut on the board, but it has no complete listing package yet (missing: {need}).\n"
                    "1. Build its own listing package in the channel's repo, in the layout its other "
                    + ("Shorts'" if vtype == "short" else "films'") + " packages already use: PACKAGE_MANIFEST.json with"
                    " title, thumbnail (the custom cover), description and tags, by that channel's studio/RULES.md."
                    + (f' Keep the title Ben OK\'d: "{ok_title}".' if ok_title else "")
                    + (" The description's first line names and links its long, and its Related video is the long."
                       if vtype == "short" else "")
                    + " Merge it through a pull request.\n"
                    "2. Upload the file Ben OK'd to YouTube Studio as Private and set publishAt in the locked cadence. "
                    "Use youtube:package on the Mini. Do not swap a file onto an existing id. "
                    f"Do not reuse {' or '.join(sorted(BANNED_REUSE_IDS))} as destinations.\n"
                    "3. Read back Private + scheduled and record it in the channel's UPLOADS register.")
            kind = "studio"
        else:
            when = f", {slot}" if slot else ""
            title = f"Upload {channel} {num} {vtype} {ver} ({title_bit}) Private{when}".strip()
            body = ("Upload to YouTube Studio as Private and set publishAt in the locked cadence. "
                    "Use youtube:package on the Mini. Do not swap a file onto an existing id. "
                    f"Do not reuse {' or '.join(sorted(BANNED_REUSE_IDS))} as destinations. "
                    "Listing package is complete (title, thumbnail, description, tags).")
            kind = "studio"
        body += long_note
        body += (f"\nApproved board card: {v.get('key') or ''}; cut: {ver}."
                 f"\nApproval/watch job: {(v.get('ask') or {}).get('job') or (v.get('approved') or {}).get('job') or ''}."
                 f"\nWatch file: {(v.get('ask') or {}).get('file') or ''}."
                 f"\nListing package: {listing.get('packageDir') or listing.get('manifest') or ('to build in step 1' if package else '')}.")
        actions.append({
            "op": "create", "key": v.get("key"), "destination": dest, "title": title, "body": body,
            "action": ("Build the listing package, then upload to YouTube Studio as Private" if package
                       else "Schedule Buffer social posts" if dest == "social" else "Upload to YouTube Studio as Private"),
            # The queue can only claim a stage on the default channel's films, so only those carry film and stage.
            "kind": kind, "film": num if channel == default_label() and re.fullmatch(r"(?:\d{3}|[A-Z]\d{2})", str(num)) else "",
            "stage": "upload" if channel == default_label() and re.fullmatch(r"(?:\d{3}|[A-Z]\d{2})", str(num)) else "",
            "repo": slug_of(channel) or channels.default(),
            "airs": slot, "version": ver, "channel": channel, "type": vtype,
            **{k: value for k, value in approval_link(v).items() if k not in ("title", "type", "channel", "version", "destination")},
        })
    return actions


def link_approval(job: dict, a: dict, by_id: dict, *, agent: str, at: dt.datetime) -> None:
    # Link Ben's approval onto the delivering job when we know the ask.
    src_id = a.get("approved_job") or ""
    src = by_id.get(src_id) if src_id else None
    over = {k: a[k] for k in ("airs", "version", "channel", "type", "title") if a.get(k)}
    if not over.get("airs") and (job.get("approved_from") or {}).get("airs"):
        over["airs"] = job["approved_from"]["airs"]
    over["number"] = a.get("number") or a.get("film") or ""
    over["card"] = a.get("key") or ""
    over["what"] = "Passed cut — deliver listing package"
    # A destination already recorded for this same card (J4462's Chief correction) is kept, not recomputed.
    prev = job.get("approved_from") if isinstance(job.get("approved_from"), dict) else {}
    prev = prev if prev.get("card") and prev.get("card") == a.get("key") else {}
    over["destination"] = lp.record_destination(prev) or a.get("destination") or "youtube"
    if prev.get("socialOnly") is True:
        over["socialOnly"] = True
    if a.get("social"):
        over["social"] = a["social"]
    # jobs.do_approved expects London wall time, not a UTC ISO cadence stamp.
    if over.get("airs"):
        over["airs"] = dt.datetime.fromisoformat(over["airs"].replace("Z", "+00:00")).astimezone(LONDON).strftime("%Y-%m-%d %H:%M")
    if src and (src.get("awaits_ben") or src.get("awaits_was") or src.get("approved_from")):
        raw = src.get("awaits_ben") or src.get("awaits_was") or {}
        entries = raw if isinstance(raw, list) else [raw]
        entry = 0
        if len(entries) > 1:
            matches = [i for i, item in enumerate(entries, 1)
                       if item.get("version") == a.get("version") and (
                           (a.get("ask_file") and item.get("file") == a["ask_file"])
                           or item.get("card") == a.get("key"))]
            entry = matches[0] if len(matches) == 1 else 0
        # Ambiguous multi-cut approvals fail closed; never mark an unidentified cut handled.
        J.do_approved(job, src, agent, at, entry=entry, over=over)
    else:
        job["approved_from"] = {
            "what": over.get("what") or "Passed cut — deliver listing package",
            "version": a.get("version") or "",
            "airs": a.get("airs") or "",
            "card": a.get("key") or "",
            "title": a.get("title") or "",
            "number": a.get("number") or a.get("film") or "",
            "type": a.get("type") or "",
            "channel": a.get("channel") or "",
            "destination": over["destination"],
            "social": over.get("social") or {},
            "job": job["id"],
            "okAt": J.studio.iso(at),
        }
    # Durable acknowledgement of precisely this tap, not any later version/undo.
    if a.get("check_at"):
        job["board_ok"] = {"id": a.get("check_id"), "at": a["check_at"],
                           "version": a.get("version") or "", "handled": True}
        job["approved_from"]["okAt"] = a["check_at"]


OK_GRACE = dt.timedelta(minutes=10)
OK_DONE_DAYS = 3   # a finished job's ask counts only this long: older ones went out without an approved_from link


def missed_oks(alljobs: list[dict], checks: dict, *, now: dt.datetime) -> list[dict]:
    """Ben's OKs that no job is carrying: one `chief` action each, for the Chief to release the cut.

    plan_actions leaves a swap to the Chief, and the board files a card as done while an older version of the film is on
    YouTube. So an OK on a replacement cut could sit unseen: Ben OK'd P-38 v02b and the Betelgeuse trim on 22 Dec 2026
    and Uranus v07b on 23 Dec, and was still being asked for all three on 25 Dec."""
    carried = [j.get("approved_from") for j in alljobs if j.get("approved_from") and j.get("status") != "cancelled"]
    asked = {j.get("ok_handoff") for j in alljobs if j.get("ok_handoff")}
    out = []
    for e in vt.ask_entries(alljobs):
        c = (checks or {}).get(vt.ask_check_id(e)) or {}
        at = vt._parse_iso(c.get("at"))
        if c.get("verdict") != "ok" or c.get("handled") or not at or now - at < OK_GRACE:
            continue
        if e["jobStatus"] not in vt.LIVE_STATUSES and now - at > dt.timedelta(days=OK_DONE_DAYS):
            continue
        if not e.get("version") or str(c.get("version") or "") != e["version"]:
            continue   # an OK on another version is not an OK on this cut
        if any(a.get("job") == e["job"] and a.get("version") == e["version"] and a.get("askId") in (None, "", e["id"])
               for a in carried):
            continue
        key = f"{e['id']}@{c['at']}"
        if key not in asked:
            out.append({"op": "chief", "key": key, "job": e["job"], "what": e.get("what") or e["id"],
                        "version": e["version"], "okAt": c["at"], "airs": e.get("airs") or "", "due": e.get("due") or ""})
    return out


def add_missed_ok(data: dict, a: dict, *, agent: str, at: dt.datetime) -> str:
    """The Chief's job for one missed OK. It releases nothing itself: which upload, swap or trim is the Chief's call."""
    if any(j.get("ok_handoff") == a["key"] for j in data["jobs"]):
        return ""
    asking = next((j for j in data["jobs"] if j["id"] == a["job"]), {})
    job = J.do_add(data, title=f"Chief: Ben OK'd {a['version']} asked in {a['job']}, release it", needs="any", kind="chief",
                   by=agent, at=at, repo=asking.get("repo") or channels.default(),
                   action="Open the job that delivers the cut Ben approved",
                   body=f"Ben OK'd this on the board at {a['okAt']} and no job is carrying it: {a['what']} ({a['version']}"
                        + (f", airs {a['airs']}" if a["airs"] else "") + f"). Asked in {a['job']}.\n\nOpen or create the job "
                        f"that delivers it, link it with `jobs.py approved <job> --from {a['job']}`, then close this one. Do not "
                        "ask Ben again.")
    job.update(ok_handoff=a["key"], due=studio_iso(at + dt.timedelta(hours=1)),
               plain="Release a film Ben has already approved")
    return job["id"]


def studio_iso(at: dt.datetime) -> str:
    return at.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def apply_actions(data: dict, actions: list[dict], *, agent: str, at: dt.datetime) -> list[str]:
    """Mutate the queue for create/unblock actions. Returns touched job ids."""
    touched = []
    by_id = {j["id"]: j for j in data["jobs"]}
    for a in actions:
        if a.get("op") == "acknowledge":
            job = by_id.get(a["job"])
            if job and job.get("status") in ("open", "claimed", "blocked"):
                link_approval(job, a, by_id, agent=agent, at=at)
                touched.append(job["id"])
        elif a.get("op") == "unblock":
            j = by_id.get(a["job"])
            if not j or j.get("status") != "blocked":
                continue
            j.update(status="open", by="", since="", eta="", result="")
            j.pop("hold", None)
            J.log(j, at, agent, "unblocked: listing package complete — ready to upload")
            link_approval(j, a, by_id, agent=agent, at=at)
            touched.append(j["id"])
        elif a.get("op") == "create":
            # Idempotent: skip if a matching open job appeared this run.
            if any(x.get("title") == a["title"] and x.get("status") in ("open", "claimed", "blocked") for x in data["jobs"]):
                continue
            kwargs = {"film": a["film"], "stage": a["stage"]} if a.get("film") and a.get("stage") else {}
            job = J.do_add(data, title=a["title"], needs="mini", body=a["body"], by=agent, at=at,
                           kind=a.get("kind") or "studio", repo=a.get("repo") or channels.default(),
                           action=a.get("action") or ("Upload to YouTube Studio as Private" if a.get("destination") != "social"
                                                      else "Schedule Buffer social posts"),
                           **kwargs)
            link_approval(job, a, by_id, agent=agent, at=at)
            touched.append(job["id"])
            by_id[job["id"]] = job
        elif a.get("op") == "chief":
            made = add_missed_ok(data, a, agent=agent, at=at)
            if made:
                touched.append(made)
    return touched


def load_status_films(root: Path, pattern: str) -> list[dict]:
    """Every per-film status file of a channel that keeps one per film (`pattern` is its channels.pipeline path),
    with PACKAGE_UPLOAD_RESULT release when present (same as kanban_snapshot)."""
    films = []
    for path in sorted(root.glob(pattern)):
        try:
            film = json.loads(path.read_text())
        except (OSError, ValueError):
            continue
        if not isinstance(film, dict):
            continue
        try:
            from kanban_snapshot import release_record
            rec = release_record(str(film.get("film") or ""), root)
            if rec:
                film["release"] = rec
        except Exception:  # noqa: BLE001 — release is best-effort; UPLOADS still attaches
            pass
        films.append(film)
    return films


def load_pipeline(slug: str) -> dict:
    """The one pipeline file of a channel that keeps its films that way, from its own checkout, plus each long's
    upload read-back from its UPLOADS.json (board_publish / kanban_snapshot path)."""
    empty: dict = {"films": []}
    try:
        base = channels.repo_path(slug)
        pipe = base / channels.pipeline(slug)["path"]
    except Exception:  # noqa: BLE001
        return empty
    if not pipe.is_file():
        return empty
    try:
        doc = json.loads(pipe.read_text())
    except (OSError, ValueError):
        return {"films": []}
    if not isinstance(doc.get("films"), list):
        return {"films": []}
    try:
        from kanban_snapshot import attach_pipeline_uploads
        attach_pipeline_uploads(base, doc)
    except Exception:  # noqa: BLE001
        pass
    return doc


def load_documents(root: Path) -> dict:
    """{slug: that channel's film document}, each read the way the channel keeps its films: a one-file channel's
    pipeline from its own checkout; a channel with one status file per film from its checkout too (the default
    channel's from `root`), with each film's upload receipt, exactly as the board's snapshot reads it. A channel
    whose checkout is not on this machine is given no document; video_tracker.build_videos then shows nothing for it."""
    documents = {}
    for slug in channels.slugs():
        kept = channels.pipeline(slug)
        if kept.get("kind") == "pipeline_json":
            documents[slug] = load_pipeline(slug)
        elif kept.get("kind") == "film_status":
            base = root if slug == channels.default() else channels.checkout(slug)
            if base:
                documents[slug] = load_status_films(Path(base), kept["path"])
    return documents


def load_briefs(root: Path) -> dict:
    path = root / "05_Analytics" / "kanban" / "film_briefs.json"
    if not path.is_file():
        return {}
    try:
        doc = json.loads(path.read_text())
    except (OSError, ValueError):
        return {}
    if isinstance(doc, dict) and isinstance(doc.get("films"), dict):
        return doc["films"]
    return doc if isinstance(doc, dict) else {}


def _saved_checks() -> dict:
    import os
    state = Path(os.environ.get("BOARD_STATE", str(Path.home() / "_desk" / "state" / "board")))
    for name in ("last.json", "board.json"):
        p = state / name
        if p.is_file():
            try:
                checks = json.loads(p.read_text()).get("checks")
                if isinstance(checks, dict):
                    return checks
            except (OSError, ValueError):
                continue
    return {}


def load_delivery_videos(root: Path, alljobs: list[dict], *, now: dt.datetime,
                         checks: dict | None = None) -> list[dict]:
    """Rebuild tracker videos the way the live board does — real PIPELINE, status.json, UPLOADS, briefs.

    Passing uploads={} (the old path) stripped youtube metadata so a Passed card that was already
    scheduled/public looked like it still needed an upload. Always load uploads_index (and HOS
    attachments); never invent YouTube ids.
    """
    uploads = vt.uploads_index(root)
    documents = load_documents(root)
    briefs = load_briefs(root)
    live = [j for j in alljobs if j.get("status") in vt.LIVE_STATUSES]
    saved = _saved_checks() if checks is None else checks
    doc = vt.build_videos(
        documents=documents,
        overrides=vt.load_overrides(root / "05_Analytics" / "kanban" / "video_overrides.json"),
        briefs=briefs,
        jobs=live,
        checks=saved,
        uploads=uploads,
        now=now,
        asks=vt.ask_entries(alljobs),
        approved=vt.approved_entries(alljobs),
        alljobs=alljobs,
    )
    return doc.get("videos") or []


def run(*, apply: bool = False, git: bool = False, agent: str = "relay",
        root: Path | None = None, at: dt.datetime | None = None,
        videos: list[dict] | None = None, checks: dict | None = None) -> dict:
    root = root or ROOT
    at = at or now_utc()
    qpath = root / "jobs" / "queue.json"
    data = queue_store.load(qpath) if qpath.is_file() else {"next_id": 1, "jobs": []}
    if videos is None:
        try:
            videos = load_delivery_videos(root, data["jobs"], now=at)
        except Exception:  # noqa: BLE001 — never block the publisher; plan with whatever we have
            videos = []
    checks = _saved_checks() if checks is None else checks
    actions = plan_actions(videos, data["jobs"], now=at, root=root) + missed_oks(data["jobs"], checks, now=at)
    result = {"at": at.isoformat().replace("+00:00", "Z"), "apply": apply, "actions": actions, "touched": [],
              "videos": len(videos)}
    if not apply:
        return result

    def mutate(d):
        current_actions = plan_actions(videos, d["jobs"], now=at, root=root)
        touched = apply_actions(d, current_actions, agent=agent, at=at)
        touched += apply_actions(d, missed_oks(d["jobs"], checks, now=at), agent=agent, at=at)   # after a create carried it
        result["touched"] = touched
        return {"touched": touched, "n": len(touched)}, None, []

    if git:
        out, err, _ = J.with_git(lambda d: (mutate(d)[0], None, [qpath, J.JOBS_MD]),
                                 f"jobs: approved_deliver ({len([a for a in actions if a.get('op') in ('create','unblock','chief')])} actions)")
        if err:
            result["error"] = err
        else:
            result["touched"] = (out or {}).get("touched") or []
    else:
        out, err, _ = mutate(data)
        if err:
            result["error"] = err
        else:
            J.save(data, qpath)
            result["touched"] = out.get("touched") or []
    return result


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--apply", action="store_true", help="write create/unblock into the queue")
    p.add_argument("--git", action="store_true", help="commit queue changes (with --apply)")
    p.add_argument("--agent", default="relay")
    args = p.parse_args(argv)
    res = run(apply=args.apply, git=args.git, agent=args.agent)
    print(json.dumps({k: res[k] for k in ("at", "apply", "touched", "error") if k in res or k == "touched"}, indent=2))
    for a in res.get("actions") or []:
        print(f"  {a.get('op'):8} {a.get('key') or '-':20} {a.get('job') or ''} {a.get('reason') or a.get('title') or ''}"[:160])
    return 1 if res.get("error") else 0


if __name__ == "__main__":
    raise SystemExit(main())
