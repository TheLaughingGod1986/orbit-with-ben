#!/usr/bin/env python3
"""Listing package readiness for Passed / Scheduled cards and the upload/social handoff (Ben, 7 Nov 2026).

A YouTube package is complete when title, thumbnail, description and tags are set.
Social-only delivery requires caption and disclosure evidence instead. The Videos Passed lane
shows what's missing, or "Ready to upload" / "Ready to post". Scheduled cards show a real
publishAt in London time only — never invent YouTube ids or schedule times.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LISTING_FIELDS = ("title", "thumbnail", "description", "tags")


def _text(value) -> str:
    return str(value or "").strip()


def _exists(root: Path, rel: str) -> bool:
    if not rel:
        return False
    p = Path(rel)
    cands = [p] if p.is_absolute() else [root / rel]
    return any(c.is_file() for c in cands)


def load_manifest(path: Path | None) -> dict | None:
    if not path or not path.is_file():
        return None
    try:
        doc = json.loads(path.read_text())
    except (OSError, ValueError):
        return None
    return doc if isinstance(doc, dict) else None


def find_manifest(root: Path, *, number: str = "", vtype: str = "", package_dir: str = "") -> Path | None:
    """Best PACKAGE_MANIFEST.json for a film/Short when one exists on disk. No invention."""
    if package_dir:
        folder = Path(package_dir) if Path(package_dir).is_absolute() else root / package_dir
        for name in ("PACKAGE_MANIFEST.json", "package_manifest.json"):
            hit = folder / name
            if hit.is_file():
                return hit
    raw = re.sub(r"[^A-Za-z0-9_-]", "", str(number or "").strip())
    num = re.sub(r"\D", "", raw)[:3]
    projects = root / "02_Video-Projects"
    if not projects.is_dir():
        return None
    folders = (sorted(projects.glob(f"{raw}_*")) if raw else []) or (sorted(projects.glob(f"{num}_*")) if num else [])
    if not folders:
        return None
    film = folders[0]
    if vtype == "short":
        # A Short must use its own package. Never fall back to the parent long's PACKAGE_MANIFEST —
        # with 0 or 2+ Short packages that would falsely mark the Short listing-complete.
        shorts = sorted(film.glob("10_Shorts/*/11_Upload-Package/PACKAGE_MANIFEST.json"))
        return shorts[0] if len(shorts) == 1 else None
    hit = film / "11_Upload-Package" / "PACKAGE_MANIFEST.json"
    return hit if hit.is_file() else None


def missing_fields(manifest: dict | None, root: Path | None = None) -> list[str]:
    """Which of title / thumbnail / description / tags are unset or point at a missing relative file."""
    root = root or ROOT
    if not isinstance(manifest, dict):
        return list(LISTING_FIELDS)
    missing: list[str] = []
    if not _text(manifest.get("title")):
        missing.append("title")
    thumb = _text(manifest.get("thumbnail") or ((manifest.get("thumbnailAbc") or [None])[0]))
    if not thumb:
        missing.append("thumbnail")
    elif root and not thumb.startswith(("/", "~")) and not _exists(root, thumb):
        missing.append("thumbnail")
    desc_inline = _text(manifest.get("description"))
    desc_file = _text(manifest.get("descriptionFile"))
    if not desc_inline and not desc_file:
        missing.append("description")
    elif desc_file and not desc_inline and root and not _exists(root, desc_file):
        missing.append("description")
    tags = manifest.get("tags")
    tags_file = _text(manifest.get("tagsFile"))
    if isinstance(tags, list):
        ok = any(_text(t) for t in tags)
    else:
        ok = bool(_text(tags) or tags_file)
    if not ok:
        missing.append("tags")
    elif tags_file and not _text(tags) and root and not _exists(root, tags_file):
        missing.append("tags")
    return missing


# Wording older watch cards used before `destination` existed (J4417). STRONG phrases say so outright; WEAK ones also
# appear on a YouTube cut that Buffer mirrors, so they count only when the text doesn't mention YouTube.
STRONG_SOCIAL_RE = re.compile(r"(?<!not )(?<!not a )(?<!isn't )\bsocial[\s_-]?only\b"
                              r"|(?<!not )\b(?:Facebook|Instagram|FB|IG)(?:\s*(?:/|\+|&|and)\s*(?:Facebook|Instagram|FB|IG))?[\s-]only\b", re.I)
WEAK_SOCIAL_RE = re.compile(r"\bFB\s*/\s*IG clip\b|\bFacebook\s*/\s*Instagram clip\b|\bOK to post via Buffer\b", re.I)


def record_destination(rec: dict | None) -> str:
    """What one record (one watch entry, approval, card or manifest) says about itself: 'social', 'youtube', or ''
    when it doesn't say. Its explicit field always beats its wording. Never looks at any other record."""
    if not isinstance(rec, dict):
        return ""
    dest = _text(rec.get("destination") or rec.get("deliverTo")).lower()
    if dest in ("social", "buffer", "facebook", "instagram", "fb/ig"):
        return "social"
    if dest == "youtube":
        return "youtube"
    if rec.get("socialOnly") is True:
        return "social"
    if rec.get("socialOnly") is False:
        return "youtube"
    blob = " ".join(_text(rec.get(k)) for k in ("what", "title", "format", "kind"))
    if STRONG_SOCIAL_RE.search(blob) or (WEAK_SOCIAL_RE.search(blob) and not re.search(r"youtube", blob, re.I)):
        return "social"
    return ""


def watch_items(job: dict | None) -> list[dict]:
    raw = (job or {}).get("awaits_ben") or (job or {}).get("awaits_was") or {}
    return [x for x in (raw if isinstance(raw, list) else [raw]) if isinstance(x, dict) and x]


def entry_destination(job: dict | None, entry: dict | None) -> str:
    """'social', 'youtube' or '' for ONE watch entry of a job (J4465). The entry's own word comes first. The job's
    brief covers it only when it can't be about another cut: the job asked about one cut, or no cut says anything.
    A sibling entry's destination is never inherited."""
    own = record_destination(entry)
    if own or not job:
        return own
    items = watch_items(job)
    if len(items) > 1 and any(record_destination(x) for x in items):
        return ""
    whole = {k: job.get(k) for k in ("destination", "deliverTo", "socialOnly") if job.get(k) is not None}
    brief = record_destination(whole)
    if brief:
        return brief
    return "social" if STRONG_SOCIAL_RE.search(_text(job.get("title")) + " " + _text(job.get("body"))) else ""


def approved_destination(rec: dict | None, job: dict | None, src: dict | None) -> str:
    """The destination of an approval record: its own word, else the exact cut it came from on the asking job (`askId`
    J1.2, or the same file and version), else the delivering job's own explicit flag. '' when none says."""
    own = record_destination(rec)
    if own or not isinstance(rec, dict):
        return own
    items = watch_items(src)
    m = re.search(r"\.(\d+)$", _text(rec.get("askId")))
    pick = None
    if m and src and len(items) > 1:
        # askId counts the entries as first asked; only trust it while that entry is still the one recorded.
        n = int(m.group(1))
        pick = items[n - 1] if n <= len(items) and _text(items[n - 1].get("file")) == _text(rec.get("file")) else None
    elif len(items) == 1:
        one = items[0]
        if all(not _text(rec.get(k)) or _text(rec.get(k)) == _text(one.get(k)) for k in ("file", "version")):
            pick = one
    if pick is not None:
        return entry_destination(src, pick)
    return record_destination({k: (job or {}).get(k) for k in ("destination", "deliverTo", "socialOnly")})


def known_destination(video: dict | None = None, manifest: dict | None = None, approved: dict | None = None) -> str:
    """The first record that says where this cut goes: card, approval, its ask, then manifest. '' when none does."""
    video = video or {}
    for src in (video, approved, video.get("approved"), video.get("ask"), manifest):
        dest = record_destination(src)
        if dest:
            return dest
    return ""


def destination_of(video: dict | None = None, manifest: dict | None = None, approved: dict | None = None) -> str:
    """youtube (default) or social (Buffer). Never invents a YouTube id."""
    return known_destination(video, manifest, approved) or "youtube"


def social_missing(doc: dict | None, root: Path) -> list[str]:
    """Social readiness is explicit caption and disclosure evidence, never YouTube packaging."""
    doc = doc or {}
    social = doc.get("social") if isinstance(doc.get("social"), dict) else doc
    caption = social.get("caption") or social.get("captions")
    caption_file = _text(social.get("captionFile"))
    missing = [] if caption or (caption_file and _exists(root, caption_file)) else ["social caption"]
    disclosed = bool(social.get("disclosure")) or isinstance(social.get("isAiGenerated"), bool)
    if not disclosed and _text(social.get("disclosureFile")):
        path = Path(_text(social["disclosureFile"]))
        rec = load_manifest(path if path.is_absolute() else root / path) or {}
        disclosed = isinstance(rec.get("isAiGenerated"), bool) and bool(_text(rec.get("decision")))
    if not disclosed:
        missing.append("social disclosure")
    return missing


def schedule_status(youtube: dict | None) -> str:
    """Plain schedule line from a known publishAt only — never invents a slot."""
    yt = youtube or {}
    if yt.get("state") != "scheduled" and not (yt.get("publishAt") and yt.get("privacy") == "private"):
        return ""
    london = _text(yt.get("publishAtLondon"))
    if london:
        clean = re.sub(r"\s*(GMT|BST|UTC)\s*$", "", london).strip()
        if not re.search(r"\bLondon\b", clean, re.I):
            clean = f"{clean} London"
        return f"Scheduled for {clean}"
    if yt.get("publishAt"):
        return f"Scheduled for {yt['publishAt']}"
    return ""


def status_line(*, missing: list[str], youtube: dict | None = None, destination: str = "youtube") -> str:
    sched = schedule_status(youtube) if destination != "social" else ""
    if sched:
        return sched
    if missing:
        return "Needs " + ", ".join(missing)
    if destination == "social":
        return "Ready to post"
    return "Ready to upload"


def inspect(manifest: dict | None = None, *, root: Path | None = None, youtube: dict | None = None,
            destination: str = "", path: Path | None = None) -> dict:
    root = root or ROOT
    doc = manifest if manifest is not None else load_manifest(path)
    dest = destination or destination_of(manifest=doc)
    missing = social_missing(doc, root) if dest == "social" else missing_fields(doc, root)
    return {
        "complete": not missing,
        "missing": missing,
        "destination": dest,
        "status": status_line(missing=missing, youtube=youtube, destination=dest),
        "manifestPath": str(path) if path else "",
        "title": _text((doc or {}).get("title")),
    }


def for_video(video: dict, root: Path | None = None) -> dict:
    """Listing block to attach on a tracker video (Passed / Scheduled)."""
    root = root or ROOT
    yt = video.get("youtube") or {}
    approved = video.get("approved") if isinstance(video.get("approved"), dict) else {}
    dest = known_destination(video, approved=approved)
    pkg = ""
    for src in (video, approved):
        if isinstance(src, dict) and src.get("packageDir"):
            pkg = str(src.get("packageDir"))
            break
    # A social clip's number names its film, so without its own package folder it must not pick up a YouTube package.
    path = None if dest == "social" and not pkg else find_manifest(
        root, number=str(video.get("number") or ""), vtype=str(video.get("type") or ""), package_dir=pkg)
    listed = video.get("listing") if isinstance(video.get("listing"), dict) else {}
    if listed.get("missing") is not None and not path:
        dest = dest or record_destination(listed) or "youtube"
        if dest != "social":
            base = {**listed, "destination": dest}
            base["status"] = status_line(missing=list(base.get("missing") or []), youtube=yt, destination=dest)
            base["complete"] = not list(base.get("missing") or [])
            return base
    if dest == "social" and not path:
        return inspect(video.get("social") or approved.get("social") or listed, root=root, destination=dest)
    return inspect(path=path, root=root, youtube=yt, destination=dest)
