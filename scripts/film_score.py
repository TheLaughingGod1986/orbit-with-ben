#!/usr/bin/env python3
"""Film score: how well a finished film is made, out of 10, before it goes live (Ben, 22 Dec 2026).

Ben: "once a film is built, we can then qualify the film is correct and improve the film before the film goes live
based off the score system". The topic score (scorecard.py, out of 6) says whether a film is worth making; this one
says whether the film we made is ready, and names what to fix.

Five checks, 2 points each. The ledger holds what was measured on the cut (times in seconds); this module turns it
into points, so nobody types a score by hand:

  opening   the title's story starts by 0:40 (2) or 1:10 (1), and its answer is not given away in the first minute
  question  the last question asked in the first minute is fully answered at 75% of the film or later (2), 50% (1)
  people    one person, or one idea nobody believed, is followed: all through (2), partly (1), not at all (0)
  payoff    details planted early that come back late: two or more (2), one (1), none (0)
  pictures  the longest any picture is held: 12 seconds or less (2), 19 (1), longer (0)

A film is ready at 8 or more with no 0. Below that it goes back for the fixes listed on its row. The marks are
provisional until the 24 December 2026 review (J5436); until then the score advises and holds nothing.

Ledger: 05_Analytics/scorecard/film_scores.json. `python3 scripts/film_score.py` prints the table.
"""
from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
LEDGER = "05_Analytics/scorecard/film_scores.json"
RULES = {"passMark": 8, "openFull": 40, "openHalf": 70, "heldFull": 0.75, "heldHalf": 0.5,
         "pictureFull": 12, "pictureHalf": 19}
CHECKS = (("opening", "Opening"), ("question", "Question held"), ("people", "Someone to follow"),
          ("payoff", "Planted and paid off"), ("pictures", "Pictures"))


def _num(v):
    return v if isinstance(v, (int, float)) and not isinstance(v, bool) else None


def points(film: dict, rules: dict = RULES) -> dict:
    """{check: 2, 1, 0, or None when it was not measured}. Nothing missing is ever counted as a pass."""
    m = film.get("measured") or {}
    length = _num(film.get("seconds"))
    start, answered, longest = _num(m.get("storyStarts")), _num(m.get("answeredAt")), _num(m.get("longestPicture"))
    out = dict.fromkeys(key for key, _ in CHECKS)
    if m.get("answerGivenAway") is True:
        out["opening"] = 0
    elif start is not None:
        out["opening"] = 2 if start <= rules["openFull"] else 1 if start <= rules["openHalf"] else 0
    if m.get("questionAsked") is False:
        out["question"] = 0
    elif answered is not None and length:
        share = answered / length
        out["question"] = 2 if share >= rules["heldFull"] else 1 if share >= rules["heldHalf"] else 0
    if m.get("followed") in ("all through", "partly", "no"):
        out["people"] = {"all through": 2, "partly": 1, "no": 0}[m["followed"]]
    if isinstance(m.get("payoffs"), list):
        out["payoff"] = min(2, len(m["payoffs"]))
    if longest is not None:
        out["pictures"] = 2 if longest <= rules["pictureFull"] else 1 if longest <= rules["pictureHalf"] else 0
    return out


def grade(film: dict, rules: dict = RULES) -> dict:
    pts = points(film, rules)
    known = [v for v in pts.values() if v is not None]
    total = sum(known) if len(known) == len(CHECKS) else None
    ready = None if total is None else total >= rules["passMark"] and 0 not in known
    return {"cut": film.get("cut", ""), "points": pts, "total": total, "outOf": 2 * len(CHECKS), "ready": ready,
            "passMark": rules["passMark"], "checks": [{"key": k, "label": label, "points": pts[k],
                                                      "why": (film.get("why") or {}).get(k, "")} for k, label in CHECKS],
            "fixes": [f for f in film.get("fixes") or [] if isinstance(f, str)],
            "markedAt": film.get("markedAt", ""), "markedBy": film.get("markedBy", ""),
            "knewResult": bool(film.get("knewResult"))}


def build(root: pathlib.Path = ROOT) -> dict:
    """{"films": {film id: grade}, "records": [...]}; empty when there is no ledger, so the board never waits on it."""
    try:
        ledger = json.loads((root / LEDGER).read_text())
    except (OSError, ValueError):
        ledger = {}
    rules = {**RULES, **(ledger.get("rules") or {})}
    return {"updatedAt": ledger.get("updatedAt", ""), "provisional": bool(ledger.get("provisional")), "rules": rules,
            "channels": ledger.get("channels") or [], "records": ledger.get("records") or [],
            "films": {f["id"]: grade(f, rules) for f in ledger.get("films") or [] if isinstance(f, dict) and f.get("id")}}


def main() -> int:
    data = build()
    for fid, g in data["films"].items():
        state = "not fully marked" if g["ready"] is None else "ready" if g["ready"] else "fix first"
        marks = " ".join(f"{c['key']}={'?' if c['points'] is None else c['points']}" for c in g["checks"])
        print(f"{fid:9} {'?' if g['total'] is None else g['total']}/{g['outOf']} {state:16} {marks}  cut {g['cut']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
