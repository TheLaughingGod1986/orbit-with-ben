#!/usr/bin/env python3
"""J6749 rollout step 1 (Chief, 24 Dec 00:45Z): draft topicResearch settings for the undated Field Order History rows,
and test each pattern offline. No API call.

  python3 jobs/reviews/J6749/ww2_topic_patterns.py --check          # offline test only
  python3 jobs/reviews/J6749/ww2_topic_patterns.py --apply          # write the settings onto the rows

Settings carry draftedBy/draftedAt only. topic_wave refuses reads and writes until reviewedBy/reviewedAt are added,
which is the Chief's review of this file (a wrong pattern gives a wrong score).
"""
from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys

BASE = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(BASE / "scripts"))
import topic_wave as tw  # noqa: E402

SCORES = BASE / "05_Analytics" / "scorecard" / "scores.json"
DRAFT = {"draftedBy": "claudecode", "draftedAt": "2026-12-24"}

# One search phrase each unless the row's own phrase misses the film's common name: every extra phrase costs about
# 408 units (one phrase = 512 units a read, two = 920), and the Chief's cap for these reads is 1,500 a day.
# Patterns are machine/event level (the 22 Dec wave counted "videos on the same machine"), searched case-blind in
# titles; off-topic hits that slip through are struck out by video id at step 3.
CONFIGS: dict[str, dict] = {
    # 024 to 029 first
    "WW2:024": {"phrases": ["p-39 airacobra"],
                "pattern": r"\bp[- ]?39\b|airacobra"},
    "WW2:025": {"phrases": ["hawker typhoon"],
                "pattern": r"hawker typhoon|\btyphoon\b.{0,60}\b(raf|ww ?2|wwii|world war|tempest|napier|sabre|rocket|"
                           r"tank[- ]?buster|falaise|fighter[- ]bomber)\b|\b(raf|ww ?2|wwii)\b.{0,40}\btyphoon\b"},
    "WW2:026": {"phrases": ["japanese zero"],
                "pattern": r"\ba6m\d?\b|akutan|(mitsubishi|captured|koga'?s?) zero|\b(japan|japanese|imperial|ijn)\b"
                           r".{0,60}(?<!ground )\bzero\b|\bzero\b.{0,60}\b(fighter|pilot|ww ?2|wwii|pacific|pearl harbou?r"
                           r"|wildcat|hellcat|corsair|dogfight)"},
    "WW2:027": {"phrases": ["pby catalina"],
                "pattern": r"\bpby\b|\bcatalina\b.{0,60}\b(flying boat|seaplane|ww ?2|wwii|bismarck|consolidated|"
                           r"black cats?|patrol|raf|navy|midway)\b|\b(consolidated|flying boat|ww ?2|wwii|raf)\b.{0,40}"
                           r"\bcatalina\b"},
    "WW2:028": {"phrases": ["b-17 ball turret"],
                "pattern": r"ball turret|\bb[- ]?17\b|flying fortress|memphis belle"},
    "WW2:029": {"phrases": ["escort carrier"],
                "pattern": r"escort carriers?|jeep carriers?|baby flat[- ]?tops?|casablanca[- ]class|\bcve[- ]?\d|"
                           r"kaiser.{0,40}carriers?"},
    # the other undated rows
    "WW2:008": {"phrases": ["the man who never was", "operation mincemeat"],
                "pattern": r"operation mincemeat|man who never was|glyndwr michael|major (william )?martin|mincemeat"
                           r".{0,40}(ww ?2|wwii|sicily|hitler|nazi|decep|spy|briefcase|corpse|body)"},
    "WW2:009": {"phrases": ["operation pedestal"],
                "pattern": r"operation pedestal|\bss ohio\b|\bohio\b.{0,40}malta|malta convoys?|santa marija"},
    "WW2:011": {"phrases": ["p-51 mustang"],
                "pattern": r"\bp[- ]?51\b|\bmustang\b.{0,60}\b(ww ?2|wwii|merlin|fighter|north american|raf|escort|"
                           r"luftwaffe|warbird)|\b(north american|merlin|rolls[- ]royce)\b.{0,40}\bmustang\b"},
    "WW2:013": {"phrases": ["ghost army"],
                "pattern": r"ghost army|23rd headquarters|special troops|\b(inflatable|fake|dummy) (tanks?|army)\b"},
    "WW2:017": {"phrases": ["pearl harbor"],
                "pattern": r"pearl harbou?r"},
    "WW2:016": {"phrases": ["battle of the bulge"],
                "pattern": r"battle of the bulge|bastogne|wacht am rhein|autumn mist|ardennes.{0,40}(1944|offensive|"
                           r"ww ?2|wwii|battle)"},
    "WW2:007": {"phrases": ["ulithi", "floating dry dock"],
                "pattern": r"ulithi|floating (dry[- ]?docks?|drydocks?)|service squadron (10|ten)|servron ?10|\babsd\b"},
    "WW2:idea-bletchley": {"phrases": ["bletchley park"],
                           "gapPhrase": "how was enigma cracked at bletchley park",
                           "pattern": r"bletchley|enigma.{0,60}(code|cipher|machine|crack|broke|break|ww ?2|wwii|german"
                                      r"|nazi|u-?boat|turing|bombe)|(code|crack|broke|break|ww ?2|wwii|german|nazi|turing"
                                      r").{0,60}enigma|turing.{0,40}(bombe|codebreak|code break)|colossus.{0,30}"
                                      r"(computer|codebreak|lorenz)"},
    "WW2:idea-atlanticwall": {"phrases": ["atlantic wall"],
                              "gapPhrase": "how was the atlantic wall built",
                              "pattern": r"atlantic ?wall|atlantikwall|rommel'?s asparagus"},
    "WW2:idea-redball": {"phrases": ["red ball express"],
                         "pattern": r"red ?ball express"},
    "WW2:idea-marketgarden": {"phrases": ["operation market garden"],
                              "pattern": r"market[- ]garden|arnhem|nijmegen|bridge too far|oosterbeek|hell'?s highway"},
    "WW2:022": {"phrases": ["yamato battleship"],
                "pattern": r"\byamato\b.{0,60}(battleship|sinking|sank|ten[- ]?go|46 ?cm|18\.1|guns?|ijn|imperial "
                           r"japanese navy)|(?<!space )(battleship|ijn|imperial japanese navy|ten[- ]?go).{0,60}\byamato\b"
                           r"|(sinking|sank|sunk|last (voyage|sortie)) of (the )?yamato|musashi.{0,40}battleship|operation ten[- ]?go"},
    "WW2:idea-seabees": {"phrases": ["seabees"],
                         "pattern": r"\bseabees?\b|naval construction battalions?"},
    "WW2:idea-iowa": {"phrases": ["uss iowa"],
                      "pattern": r"\buss iowa\b|iowa[- ]class|\biowa\b.{0,40}battleships?|\biowa'?s\b.{0,20}\b(16|guns?|turrets?)\b|\bbb-6[1-4]\b|"
                                 r"uss (new jersey|missouri|wisconsin)\b"},
    "WW2:idea-i400": {"phrases": ["i-400"],
                      "pattern": r"\bi-?400\b|sen[- ]?toku|submarine (aircraft )?carriers?|aircraft[- ]carrying "
                                 r"submarines?|seiran"},
    "WW2:idea-norden": {"phrases": ["norden bombsight"],
                        "pattern": r"norden (bomb)?sight|\bnorden\b.{0,40}(bomb|ww ?2|wwii)|pickle[- ]barrel"},
    "WW2:idea-willowrun": {"phrases": ["willow run"],
                           "pattern": r"willow run|b-?24.{0,60}(an hour|per hour|every hour|factory|ford|production|"
                                      r"assembly)|(ford|factory|assembly line).{0,60}\bb-?24\b|liberator.{0,40}"
                                      r"(ford|factory)"},
    "WW2:idea-gustav": {"phrases": ["schwerer gustav"],
                        "pattern": r"schwerer gustav|\bgustav\b.{0,40}(gun|cannon|railway|artillery)|\bdora\b.{0,40}"
                                   r"(gun|cannon|railway)|80 ?cm.{0,30}(gun|kanone|railway)|(railway|rail) guns?.{0,40}"
                                   r"(nazi|german|hitler|ww ?2|wwii)|(nazi|german|hitler)'?s? (super |giant )?(railway|rail) guns?"},
}

# Offline test. The 22 Dec note (ww2 05_Analytics/search_research/2026-12-22.md) names its hits by description, not by
# full title; these are those descriptions as title-like strings, plus typical titles and the known traps.
ON = {
    "WW2:024": ["Why the Soviets Loved the P-39", "What it was like inside a P-39 Airacobra", "Bell P39 Airacobra"],
    "WW2:025": ["Hawker Typhoon: Why Its Tail Kept Breaking Off", "The RAF Typhoon that hunted tanks at Falaise"],
    "WW2:026": ["Why a captured Zero locked up at speed", "The Akutan Zero", "Mitsubishi A6M Zero", "Japanese Zero vs Wildcat"],
    "WW2:027": ["Inside the PBY Catalina", "How a Catalina found the Bismarck", "Consolidated Catalina flying boat"],
    "WW2:028": ["B-17 ball turret", "The B-17 Ball Turret Gunner", "Inside a B17 Flying Fortress", "Memphis Belle"],
    "WW2:029": ["Escort Carriers: How Kaiser Built 50 in a Year", "Casablanca-class escort carrier", "Jeep Carriers of WW2"],
    "WW2:008": ["Operation Mincemeat", "The Man Who Never Was", "How a corpse fooled Hitler: Mincemeat and Sicily"],
    "WW2:009": ["Operation Pedestal", "How SS Ohio Reached Malta", "The Malta Convoy that saved the island"],
    "WW2:011": ["P-51 Mustang: Why It Needed a British Engine", "P51 Mustang", "The Merlin Mustang"],
    "WW2:013": ["The Ghost Army of WW2", "Inflatable tanks fooled Germany"],
    "WW2:017": ["Pearl Harbor: How 6 Battleships Returned to War", "Pearl Harbour attack"],
    "WW2:016": ["Battle of the Bulge", "Bastogne 1944", "The Ardennes Offensive"],
    "WW2:007": ["Ulithi Atoll", "WW2 Floating Dry Docks: Lifting Whole Battleships", "Service Squadron 10"],
    "WW2:idea-bletchley": ["Bletchley Park", "How was Enigma cracked?", "The Enigma Code", "Turing's Bombe"],
    "WW2:idea-atlanticwall": ["Atlantic Wall: building Hitler's coastline", "The Atlantic Wall Had 3 Engineering Flaws"],
    "WW2:idea-redball": ["Red Ball Express: the trucks that fuelled Patton"],
    "WW2:idea-marketgarden": ["Operation Market Garden", "Arnhem 1944", "A Bridge Too Far"],
    "WW2:022": ["Yamato: the biggest battleship ever built", "The sinking of the Yamato", "Battleship Yamato's 46cm guns"],
    "WW2:idea-seabees": ["Seabees: the Navy's fighting builders", "The Seabee who built 111 airstrips"],
    "WW2:idea-iowa": ["Iowa-class battleships", "USS Iowa's guns", "How Iowa's guns worked", "USS Missouri"],
    "WW2:idea-i400": ["I-400: Japan's submarine aircraft carriers", "The I400 submarine", "Sen Toku"],
    "WW2:idea-norden": ["Norden bombsight: the pickle-barrel myth", "The Norden Bombsight"],
    "WW2:idea-willowrun": ["Willow Run: a B-24 bomber an hour", "Ford's B-24 factory"],
    "WW2:idea-gustav": ["Schwerer Gustav: the biggest gun ever fired", "The Gustav Gun", "Nazi railway guns"],
}
OFF = {
    "WW2:025": ["Super Typhoon hits the Philippines", "Eurofighter Typhoon vs F-35"],
    "WW2:026": ["Ground Zero: Japan after Hiroshima", "Zero to hero", "Coke Zero taste test"],
    "WW2:027": ["Catalina Island travel vlog", "Catalina Wine Mixer"],
    "WW2:028": ["Ball python care", "Turret lathe restoration"],
    "WW2:029": ["Aircraft carrier landing", "Henry Kaiser biography"],
    "WW2:008": ["Christmas mincemeat pies recipe"],
    "WW2:009": ["Ohio State vs Michigan"],
    "WW2:011": ["2026 Ford Mustang review", "Mustang horses running wild"],
    "WW2:013": ["Ghost of Tsushima army build"],
    "WW2:016": ["How to lose belly bulge"],
    "WW2:idea-bletchley": ["Enigma - Sadeness", "Alan Turing and the Turing test for AI"],
    "WW2:idea-redball": ["Red ball challenge"],
    "WW2:022": ["Space Battleship Yamato 2199 opening", "Yamato Transport delivery"],
    "WW2:idea-seabees": ["Bees in the garden"],
    "WW2:idea-iowa": ["Iowa State football", "Missouri river flood"],
    "WW2:idea-i400": ["I-40 road trip"],
    "WW2:idea-norden": ["Norden: Nordic noir series trailer"],
    "WW2:idea-willowrun": ["Willow tree pruning"],
    "WW2:idea-gustav": ["Gustav Klimt paintings", "Hurricane Gustav 2008"],
}


def check(rows: dict[str, dict]) -> list[str]:
    problems = []
    for rid, cfg in CONFIGS.items():
        row = rows[rid]
        v = tw.validate_config({**cfg})
        tw.check_reviewed({**v, "reviewedBy": "offline-test", "reviewedAt": "2026-12-24"}, row)  # own phrase + pattern
        pat = re.compile(v["pattern"], re.I)
        for t in ON.get(rid, []):
            if not pat.search(t):
                problems.append(f"{rid} MISSES on-topic {t!r}")
        for t in OFF.get(rid, []):
            if pat.search(t):
                problems.append(f"{rid} MATCHES off-topic {t!r}")
    return problems


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    doc = json.loads(SCORES.read_text())
    rows = {r["id"]: r for r in doc["items"]}
    missing = [rid for rid in CONFIGS if rid not in rows]
    if missing:
        sys.exit(f"rows not in scores.json: {missing}")
    undated = sorted(r["id"] for r in doc["items"] if r.get("channel") == "ww2" and not r.get("air"))
    print(f"undated ww2 rows: {len(undated)}; configured: {len(CONFIGS)}; unconfigured: "
          f"{sorted(set(undated) - set(CONFIGS)) or 'none'}")
    problems = check(rows)
    print("\n".join(problems) if problems else "offline test: every on-topic example matched, no off-topic trap did")
    units = sum(tw.plan_cost(c["phrases"], ["medium", "long"], 1) for c in CONFIGS.values())
    print(f"one full read of every row: {units} units (cap 1,500 a day -> about {-(-units // 1500)} days)")
    if a.apply:
        if problems:
            sys.exit("not applied: offline test has problems")
        for rid, cfg in CONFIGS.items():
            rows[rid]["topicResearch"] = {"phrases": cfg["phrases"], "pattern": cfg["pattern"], "exclude": [],
                                          "gapPhrase": cfg.get("gapPhrase", cfg["phrases"][0]), **DRAFT}
        SCORES.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
        print(f"wrote topicResearch on {len(CONFIGS)} rows")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
