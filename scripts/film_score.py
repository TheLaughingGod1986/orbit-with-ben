#!/usr/bin/env python3
"""Film score: how well a finished film is made, out of 10, before it goes live, on every channel (Ben, 22 Dec 2026).

Ben: "once a film is built, we can then qualify the film is correct and improve the film before the film goes live
based off the score system". The topic score (scorecard.py, out of 6) says whether a film is worth making; this one
says whether the film we made is ready, and names what to fix. Ben, the same day: "scoring the packaging, the title and
research, and scoring the video itself ... every single channel". So there are two scores out of 10:

  1. Topic, title and thumbnail: the topic's 6 points, plus 2 for the title and 2 for the thumbnail (`packaging`).
     title      says plainly what the film is about (1) and carries a hook: a question, number, person or turn (1)
     thumbnail  reads at phone size (1) and tells the same story as the title (1)
  2. The film: the five checks below.

Five checks, 2 points each. The ledger holds what was measured on the cut (times in seconds); this module turns it
into points, so nobody types a score by hand:

  opening   the title's story starts by 0:40 (2) or 1:10 (1), and its answer is not given away in the first minute
  question  the main question (the title's, or the last asked in the first minute, whichever is settled later) is fully
            answered at 75% of the film or later (2), 50% (1)
  people    one person, mission, object or idea with something at stake is followed: all through (2), partly (1), no (0)
  payoff    details planted early that come back late: two or more (2), one (1), none (0)
  pictures  the longest any picture is held: 12 seconds or less (2), 19 (1), longer (0)

And one must-pass that carries no points (Ben, 27 Dec 2026: "should not all films pass this"):

  first look  the thing the title names is on screen by 0:03 and its name is spoken or written by 0:10. Most home-page
              viewers never clicked a thumbnail, so the first pictures have to say what the film is. A miss sends the
              film back whatever its total. A film marked before 28 Dec 2026 and never
              checked says so.

A second must-pass, also without points (31 Dec 2026):

  loud enough  the finished mix measures -16 to -13 LUFS (`sfx_kit.py mix <cut>`; the target is about -14). YouTube
              turns loud videos down but never turns quiet ones up. Three History of Science films had passed every
              other check at -19 to -20, about 5 dB under everything around them.

Both scores need 8 out of 10 (Ben, 23 Dec 2026: "Ok go with 8 out of 10 for both"). The first also needs at least 5 of
the topic's 6 points, so a strong title and thumbnail cannot carry a weak topic. The second needs no 0. Below that the
film goes back for the fixes listed on its row, for at most two rounds; then the Chief decides.

Ledger: 05_Analytics/scorecard/film_scores.json. `python3 scripts/film_score.py` prints the table.
"""
from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
LEDGER = "05_Analytics/scorecard/film_scores.json"
RULES = {"passMark": 8, "firstMark": 8, "topicMark": 5, "openFull": 40, "openHalf": 70, "heldFull": 0.75, "heldHalf": 0.5,
         "pictureFull": 12, "pictureHalf": 19, "seenBy": 3, "namedBy": 10, "firstLookFrom": "2026-12-28",
         "quietest": -16.0, "loudest": -13.0, "loudFrom": "2027-01-01"}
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


def clock(seconds) -> str:
    return f"{int(seconds) // 60}:{int(seconds) % 60:02d}"


def first_look(film: dict, rules: dict = RULES) -> dict:
    """Is the title's subject seen and named at once? `ok` is None when either was not measured; `needed` says whether
    that holds the film (every film marked from the day the check began)."""
    m = film.get("measured") or {}
    seen, named = _num(m.get("subjectSeen")), _num(m.get("subjectNamed"))
    late = []
    if seen is not None and seen > rules["seenBy"]:
        late.append(f"Its subject is not on screen until {clock(seen)}. Show it from the first second.")
    if named is not None and named > rules["namedBy"]:
        late.append(f"Its subject is not named until {clock(named)}. Say it or write it on screen in the first {rules['namedBy']} seconds.")
    ok = False if late else None if None in (seen, named) else True
    return {"ok": ok, "seen": seen, "named": named, "fixes": late,
            "needed": str(film.get("markedAt") or "") >= rules["firstLookFrom"]}


def loud_enough(film: dict, rules: dict = RULES) -> dict:
    """Is the finished mix as loud as the videos around it? `ok` is None when `measured.loudness` was not read."""
    lufs = _num((film.get("measured") or {}).get("loudness"))
    ok = None if lufs is None else rules["quietest"] <= lufs <= rules["loudest"]
    fixes = [] if ok is not False else [f"Its sound is too {'quiet' if lufs < rules['quietest'] else 'loud'} "
                                        f"({lufs:.1f} LUFS, wanted about -14). Change the volume only; keep the picture and words."]
    return {"ok": ok, "lufs": lufs, "fixes": fixes, "needed": str(film.get("markedAt") or "") >= rules["loudFrom"]}


def viewers(film: dict) -> dict | None:
    """What viewers did after launch, beside the marks that tried to predict it (Ben, 27 Dec 2026: "what can we bring
    into the score system based on what we know"). Never changes a mark. `small` names the readings too thin to judge."""
    v = film.get("viewers")
    if not isinstance(v, dict):
        return None
    out = {k: _num(v.get(k)) for k in ("shown", "clicked", "homeViews", "homeStayed", "watchers", "at1", "at10")}
    if all(out[k] is None for k in ("clicked", "homeStayed", "at1", "at10")):
        return None
    small = [name for name, size, least in (("clicked", "shown", 1000), ("homeStayed", "homeViews", 100),
                                            ("at1", "watchers", 100), ("at10", "watchers", 100))
             if out[name] is not None and (out[size] or 0) < least]
    return {**out, "small": small, "at": str(v.get("at") or "")}


def packaging(film: dict) -> dict | None:
    """The title and thumbnail, 2 points each, or None when the row has no packaging. An unread half leaves it unknown."""
    p = film.get("packaging")
    if not isinstance(p, dict):
        return None
    pair = lambda a, b: None if not all(isinstance(p.get(k), bool) for k in (a, b)) else int(p[a]) + int(p[b])  # noqa: E731
    title, thumb = pair("titlePlain", "titleHook"), pair("thumbReads", "thumbSameStory")
    why = p.get("why") or {}
    return {"title": title, "thumbnail": thumb, "total": None if None in (title, thumb) else title + thumb, "outOf": 4,
            "checks": [{"key": "title", "label": "Title", "points": title, "why": why.get("title", "")},
                       {"key": "thumbnail", "label": "Thumbnail", "points": thumb, "why": why.get("thumbnail", "")}],
            "fixes": [f for f in film.get("packFixes") or [] if isinstance(f, str)]}


def first_score(topic: int | None, pack: dict | None, rules: dict = RULES) -> dict | None:
    """Score 1 out of 10: the topic's points (out of 6) plus the packaging's (out of 4). Unknown while either is."""
    if pack is None:
        return None
    known = isinstance(topic, int) and pack["total"] is not None
    total = topic + pack["total"] if known else None
    return {"total": total, "outOf": 10, "passMark": rules["firstMark"], "topicMark": rules["topicMark"],
            "ready": total >= rules["firstMark"] and topic >= rules["topicMark"] if known else None}


def second(film: dict) -> dict | None:
    """The independent keep-watching mark, 0 to 10, or None. It sits beside the score and never changes it."""
    s = film.get("second")
    mark = _num(s.get("mark")) if isinstance(s, dict) else None
    return {"mark": mark, "outOf": 10, "by": s.get("by", ""), "at": s.get("at", "")} if mark is not None and 0 <= mark <= 10 else None


def grade(film: dict, rules: dict = RULES) -> dict:
    pts = points(film, rules)
    known = [v for v in pts.values() if v is not None]
    total = sum(known) if len(known) == len(CHECKS) else None
    look = first_look(film, rules)
    ready = None if total is None else total >= rules["passMark"] and 0 not in known
    loud = loud_enough(film, rules)
    if ready and any(must["ok"] is not True for must in (look, loud)):
        missed = any(must["ok"] is False for must in (look, loud))
        unread = any(must["ok"] is None and must["needed"] for must in (look, loud))
        ready = False if missed else None if unread else ready
    return {"cut": film.get("cut", ""), "points": pts, "total": total, "outOf": 2 * len(CHECKS), "ready": ready,
            "passMark": rules["passMark"], "checks": [{"key": k, "label": label, "points": pts[k],
                                                      "why": (film.get("why") or {}).get(k, "")} for k, label in CHECKS],
            "fixes": look["fixes"] + loud["fixes"] + [f for f in film.get("fixes") or [] if isinstance(f, str)],
            "firstLook": look, "loud": loud,
            "viewers": viewers(film),
            "packaging": packaging(film), "calm": film.get("format") == "calm",
            "markedAt": film.get("markedAt", ""), "markedBy": film.get("markedBy", ""),
            "knewResult": bool(film.get("knewResult")), "blind": bool(film.get("blind")) and not film.get("knewResult"),
            "second": second(film)}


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
        look = {True: "first look yes", False: "first look NO", None: "first look not checked"}[g["firstLook"]["ok"]]
        loud = {True: "loud enough", False: "TOO QUIET OR LOUD", None: "sound level not checked"}[g["loud"]["ok"]]
        print(f"{fid:9} {'?' if g['total'] is None else g['total']}/{g['outOf']} {state:16} {marks}  {look}  {loud}  cut {g['cut']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
