#!/usr/bin/env python3
"""Which channel gets the work and the credits first (Ben, 9 Oct 2026: "each channel has 4 videos a month ... if we
have 4 videos already set up on Orbit and complete, then we need to work on History of Science ... allocate credits
accordingly").

  python3 scripts/channel_balance.py --hos <history-of-science checkout> [--today YYYY-MM-DD] [--months 3] [--json]

For each channel and each month from this one on, it counts the long videos airing that month and how many are
**complete** (the edit has passed: OWB `status.json` stage `edit` done, HOS PIPELINE.json stage `edit` done).
The target is 1 a month (Ben, 23 Dec 2026: Field Order History comes first; it was 4).

**Priority:** the channel whose earliest month is short of the target goes first. A month with fewer films
planned counts as short too, because those films still have to be made (from next month on: this month's aired films
drop out of the records). A channel that is resting (`resting` in jobs/WIP.json, until a date) owes no film nobody has
planned, so it never goes first for one. If both channels are short in the same
month, the one further from the target goes first; if that's equal too, the one whose next unfinished film airs sooner.
Every credit spend (ElevenLabs, Vertex, Flow) and every job pick follows this. The other channel's work still runs
when the priority channel has nothing an agent can do right now, so no one sits idle."""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path

TARGET = 1      # one new long a month on Orbit and on History of Science (Ben, 23 Dec 2026; was 4 from 9 Oct 2026)
REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import channels  # noqa: E402
import channel_films  # noqa: E402

NAMES = {c["slug"]: c["name"] for c in channels.all_channels()}


def months_from(today: dt.date, n: int) -> list[str]:
    y, m, out = today.year, today.month, []
    for _ in range(n):
        out.append(f"{y:04d}-{m:02d}")
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)
    return out


def resting(today: dt.date, path: Path = REPO / "jobs" / "WIP.json") -> set[str]:
    """Channels Ben has rested: no new long is started on them before the date."""
    try:
        rest = json.loads(path.read_text(encoding="utf-8")).get("resting") or {}
    except (OSError, ValueError):
        return set()
    return {channels.get(k)["slug"] for k, v in rest.items() if today.isoformat() < v["until"]}


def tally(films: list[dict], months: list[str], rest: bool = False) -> dict:
    res = {}
    for mo in months:
        fs = sorted((f for f in films if f["air"].startswith(mo)), key=lambda f: f["air"])
        done = sum(f["complete"] for f in fs)
        # This month's films that already aired drop out of the records, so a gap in the current month counts only
        # when one of its films is still unfinished; a missing film is only planned for from next month on.
        current = mo == months[0]
        short = max(0, min(TARGET, len(fs)) - done) if current or rest else max(0, TARGET - done)
        res[mo] = dict(planned=len(fs), complete=done, short=short, unplanned=0 if current or rest else max(0, TARGET - len(fs)),
                       films=[f"{f['id']}{'' if f['complete'] else '*'}" for f in fs])
    return res


def films_for(slug: str, root: Path | None = None) -> list[dict]:
    """Aired-dated films of any channel, in the shape tally() reads (via channel_films)."""
    return [dict(id=f["id"], title=f["title"], air=f["air"], complete=f["stages"].get("edit") == "done")
            for f in channel_films.films(slug, root) if f["air"]]


def priority(first: list[dict], second: list[dict], today: dt.date, n: int = 3) -> dict:
    """The two-channel form the tests and older callers use: the first two channels, in registry order."""
    return priority_all(dict(zip(channels.slugs(), (first, second))), today, n)


def priority_all(by_channel: dict, today: dt.date, n: int = 3, rest: set[str] = frozenset()) -> dict:
    months = months_from(today, n)
    t = {ch: tally(fs, months, ch in rest) for ch, fs in by_channel.items()}

    def key(ch: str, films: list[dict]):
        first = next((i for i, mo in enumerate(months) if t[ch][mo]["short"] > 0), len(months))
        short = t[ch][months[first]]["short"] if first < len(months) else 0
        nxt = min((f["air"] for f in films if not f["complete"] and f["air"] >= today.isoformat()), default="9999")
        return (first, -short, nxt)

    k = {ch: key(ch, fs) for ch, fs in by_channel.items()}
    first = min(k, key=lambda c: k[c])
    other = min((c for c in k if c != first), key=lambda c: k[c], default=first)
    why_month = months[k[first][0]] if k[first][0] < len(months) else None
    if why_month:
        a, b = t[first][why_month], t[other][why_month]
        why = (f"{NAMES[first]} has {a['complete']} of {TARGET} complete for {why_month}"
               f" ({a['planned']} planned); {NAMES[other]} has {b['complete']} of {TARGET} ({b['planned']} planned).")
    else:
        why = f"{'Both channels have' if len(k) == 2 else 'Every channel has'} {TARGET} complete for every month checked."
    return dict(today=today.isoformat(), target=TARGET, months=months, first=first, first_name=NAMES[first],
                why=why, channels=t)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    # One flag per channel that lives in another repo (--<slug> <checkout>); the registry decides which exist.
    elsewhere = [c for c in channels.slugs() if channels.checkout(c) != channels.ROOT]
    for c in elsewhere:
        ap.add_argument(f"--{c}", type=Path, default=None, help=f"{channels.name(c)} checkout (default: channels.repo_path)")
    ap.add_argument("--today", default=None)
    ap.add_argument("--months", type=int, default=3)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    today = dt.date.fromisoformat(a.today) if a.today else dt.date.today()
    res = priority_all({c: films_for(c, getattr(a, c, None)) for c in channels.slugs()}, today, a.months,
                       resting(today))
    if a.json:
        print(json.dumps(res, indent=2))
        return 0
    print(f"First: {res['first_name']}. {res['why']}")
    for ch in channels.slugs():
        row = "  ".join(f"{mo}: {v['complete']}/{TARGET} complete, {v['planned']} planned [{' '.join(v['films'])}]"
                        for mo, v in res["channels"][ch].items())
        print(f"  {NAMES[ch]:<20} {row}")
    print("  (* = not complete yet)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
