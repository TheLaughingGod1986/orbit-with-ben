"""Old closed jobs live in jobs/archive/queue_YYYY-MM.json so jobs/queue.json stays small (J6667).

An archive file holds one job per line, the id first, grouped by the month of the job's last change:

    {"jobs": [
    {"id": "J0001", ...},
    {"id": "J0002", ...}
    ]}

Archive files are append-only: a run only adds lines; a line once written is never changed or removed (the
archive() check below refuses to rewrite a file whose old lines would not survive byte for byte).

jobs.load() merges the archive back in, so every lookup by id (after, ref, recheck_of, review_of, taskKeys,
awaits_ben, show, board links) still resolves and an archived job keeps its real closed state. jobs.save() leaves
out a job that is unchanged from its archived copy. A job that has changed since (a reopen) is written to the live
queue again and the live copy wins on the next load; its archived line stays as it was.

Interrupted runs are safe: the archive is written first (atomic rename), the live queue second. A job left in both
loads once (live wins) and the next run finishes moving it.
"""
from __future__ import annotations

import datetime as dt
import json
import os
import pathlib
import re

CLOSED = ("done", "cancelled")
LIVE = ("open", "claimed", "blocked")
AGE_DAYS = 21
JOB_ID = re.compile(r"\bJ\d{3,}(?:[a-z]{1,3}\d*)?\b")
HEAD, TAIL = '{"jobs": [\n', "\n]}\n"


def archive_dir(queue: pathlib.Path) -> pathlib.Path:
    return queue.parent / "archive"


def line(job: dict) -> str:
    return json.dumps({"id": job["id"], **{k: v for k, v in job.items() if k != "id"}}, ensure_ascii=False)


def read_lines(path: pathlib.Path) -> list[str]:
    text = path.read_text()
    if not text.startswith(HEAD) or not text.endswith(TAIL):
        raise ValueError(f"{path.name}: not an archive file")
    body = text[len(HEAD):-len(TAIL)]
    return [ln.removesuffix(",") for ln in body.split("\n")] if body else []


def files(queue: pathlib.Path) -> list[pathlib.Path]:
    d = archive_dir(queue)
    return sorted(d.glob("queue_????-??.json")) if d.is_dir() else []


def load(queue: pathlib.Path) -> dict[str, str]:
    """{job id: its archived line} across every archive file next to `queue`."""
    out: dict[str, str] = {}
    for f in files(queue):
        for ln in read_lines(f):
            jid = json.loads(ln)["id"]
            out.setdefault(jid, ln)
    return out


def last_change(job: dict) -> str:
    stamps = [h.get("at", "") for h in job.get("history") or []] + [job.get("created_at") or "", job.get("since") or ""]
    return max((s for s in stamps if s), default="")


def parse(stamp: str) -> dt.datetime | None:
    try:
        return dt.datetime.fromisoformat(stamp.replace("Z", "+00:00"))
    except ValueError:
        return None


def named_by_live(data: dict) -> set[str]:
    """Every job id that a live job, the focus or the urgent list mentions anywhere: these stay in the live queue."""
    text = json.dumps([j for j in data["jobs"] if j.get("status") not in CLOSED])
    text += json.dumps({k: v for k, v in data.items() if k != "jobs"})
    return set(JOB_ID.findall(text))


def eligible(data: dict, at: dt.datetime, days: int = AGE_DAYS) -> list[dict]:
    keep = named_by_live(data)
    cut = at - dt.timedelta(days=days)
    out = []
    for j in data["jobs"]:
        if j.get("status") not in CLOSED or j["id"] in keep:
            continue
        when = parse(last_change(j))
        if when and when.tzinfo and when < cut:
            out.append(j)
    return out


def write_atomic(path: pathlib.Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(text)
    os.replace(tmp, path)


def append(path: pathlib.Path, new: list[str]) -> None:
    old = read_lines(path) if path.exists() else []
    lines = old + new
    text = HEAD + ",\n".join(lines) + TAIL
    assert read_lines_text(text)[:len(old)] == old, f"{path.name}: append would change archived lines"
    write_atomic(path, text)


def read_lines_text(text: str) -> list[str]:
    body = text[len(HEAD):-len(TAIL)]
    return [ln.removesuffix(",") for ln in body.split("\n")] if body else []
