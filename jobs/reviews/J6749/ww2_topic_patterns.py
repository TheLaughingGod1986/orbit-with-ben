#!/usr/bin/env python3
"""J6749 rollout step 1 (Chief, 24 Dec 00:45Z; tightened in J6949 per PR #2270 review #8015683402):
draft topicResearch settings for the undated Field Order History rows, and test each pattern offline. No API call.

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
DRAFT = {"draftedBy": "gemini", "draftedAt": "2026-12-24"}

# One search phrase each unless the row's own phrase misses the film's common name: every extra phrase costs about
# 408 units (one phrase = 512 units a read, two = 920), and the Chief's cap for these reads is 1,500 a day.
# Patterns are machine/event level (the 22 Dec wave counted "videos on the same machine"), searched case-blind in
# titles; off-topic hits that slip through are struck out by video id at step 3.
CONFIGS: dict[str, dict] = {
    # 024 to 029 first
    "WW2:024": {"phrases": ["p-39 airacobra"],
                "pattern": r"\bp[- ]?39(?![0-9])|airacobra"},
    "WW2:025": {"phrases": ["hawker typhoon"],
                "pattern": r"^(?!.*eurofighter).*(?:hawker typhoons?|\btyphoons?\b.{0,60}\b(?:raf|ww ?2|wwii|"
                           r"world war|tempest|hawker|napier|sabre|normandy|panzers?|rockets?|tank[- ]?busters?|"
                           r"falaise|fighter[- ]?bombers?)\b|\b(?:raf|ww ?2|wwii|world war|tempest|hawker|napier|"
                           r"sabre|normandy|panzers?|rockets?|tank[- ]?busters?|falaise|fighter[- ]?bombers?)\b"
                           r".{0,60}\btyphoons?\b)"},
    "WW2:026": {"phrases": ["japanese zero"],
                "pattern": r"\ba6m\w*\b|\bzeke\b|\bakutan\b|\b(?:mitsubishi|japanese|imperial|captured|koga['\u2019]?s?|"
                           r"super[- ]?|japan['\u2019]?s) ?['\u2018\"]?zeros?(?:['\u2019]s)?\b|(?<!ground )\bzeros?"
                           r"(?:['\u2019]s)?\b.{0,60}(?:(?<!street )\bfighters?\b|\b(?:pilots?|aces?|squadrons?|metal|"
                           r"captured|wings?|cockpit|allies|outclassed|out[- ]?rolled|ww ?2|wwii|pacific|"
                           r"pearl harbou?r|midway|alaska|wildcats?|hellcats?|corsairs?|p-?38s?|dogfights?|"
                           r"air superiority|spitfires?|aircraft|japanese engines?)\b)|(?:(?<!street )\bfighters?\b|"
                           r"\b(?:pilots?|aces?|squadrons?|metal|captured|wings?|cockpit|allies|outclassed|"
                           r"out[- ]?rolled|ww ?2|wwii|pacific|pearl harbou?r|midway|alaska|wildcats?|hellcats?|"
                           r"corsairs?|p-?38s?|dogfights?|air superiority|spitfires?|aircraft)\b).{0,60}"
                           r"(?<!ground )\bzeros?(?:['\u2019]s)?\b|(?<!ground )\bzeros?(?:['\u2019]s)?\b.{0,25}"
                           r"\b(?:flies|flying|flew|engine)\b.{0,35}\b(?:japanese|pacific|ww ?2|wwii|dive|fighter)\b"},
    "WW2:027": {"phrases": ["pby catalina"],
                "pattern": r"\bpby(?:[a-z]|-?\d\w*)?\b|\bcanso\b|\bcatalinas?\b.{0,60}\b(?:flying boats?|seaplanes?|"
                           r"ww ?2|wwii|bismarck|consolidated|black cats?|patrol|raf|navy|midway|pacific|aleutians|"
                           r"u-?boats?|rescue|crews?|pilots?|aircraft|planes?|warbirds?|restoration)\b|\b(?:flying boats?|"
                           r"seaplanes?|ww ?2|wwii|bismarck|consolidated|black cats?|patrol|raf|navy|midway|pacific|"
                           r"aleutians|u-?boats?|rescue|crews?|pilots?|aircraft|planes?|warbirds?|restoration)\b"
                           r".{0,60}\bcatalinas?\b"},
    "WW2:028": {"phrases": ["b-17 ball turret"],
                "pattern": r"ball turret|\bb[- ]?17(?![0-9])|flying fortress"},
    "WW2:029": {"phrases": ["escort carrier"],
                "pattern": r"escort carriers?|jeep carriers?|baby flat[- ]?tops?|casablanca[- ]class|"
                           r"\buss casablanca\b|\bcve[- ]?\d|kaiser.{0,40}carriers?"},
    # the other undated rows
    "WW2:008": {"phrases": ["the man who never was", "operation mincemeat"],
                "pattern": r"operation mincemeat|man who never was|glyndwr michael|major (?:william )?martin|"
                           r"\bmincemeat\b.{0,40}(?:ww ?2|wwii|sicily|hitler|nazi|decep|spy|briefcase|corpse|body)|"
                           r"(?:ww ?2|wwii|sicily|hitler|nazi|decep|spy|briefcase|corpse|body).{0,40}\bmincemeat\b"},
    "WW2:009": {"phrases": ["operation pedestal"],
                "pattern": r"operation pedestal|\bss ohio\b|\bohio\b.{0,40}\bmalta\b|\bmalta\b.{0,40}\bohio\b|"
                           r"malta convoys?|santa marija"},
    "WW2:011": {"phrases": ["p-51 mustang"],
                "pattern": r"\bp[- ]?51(?![0-9])|\bmustangs?\b.{0,60}\b(?:ww ?2|wwii|merlin|rolls[- ]?royce|fighters?|"
                           r"north american|raf|escort|luftwaffe|warbirds?)\b|\b(?:ww ?2|wwii|merlin|rolls[- ]?royce|"
                           r"fighters?|north american|raf|escort|luftwaffe|warbirds?)\b.{0,60}\bmustangs?\b"},
    "WW2:013": {"phrases": ["ghost army"],
                "pattern": r"ghost army|23rd headquarters(?: special troops)?|\b(?:inflatable|fake|dummy) (?:tanks?|army)\b"},
    "WW2:017": {"phrases": ["pearl harbor"],
                "pattern": r"pearl harbou?r"},
    "WW2:016": {"phrases": ["battle of the bulge"],
                "pattern": r"battle of the bulge|bastogne|wacht am rhein|autumn mist|\bardennes\b.{0,40}"
                           r"\b(?:1944|offensive|ww ?2|wwii|battle)\b|\b(?:1944|offensive|ww ?2|wwii|battle)\b.{0,40}"
                           r"\bardennes\b"},
    "WW2:007": {"phrases": ["ulithi", "floating dry dock"],
                "pattern": r"ulithi|floating (?:dry[- ]?docks?|drydocks?)|service squadron (?:10|ten)|servron ?10|"
                           r"\babsds?\b"},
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
                "pattern": r"^(?!.*space battleship).*(?:\byamato\b.{0,60}(?:battleships?|sinking|sank|sunk|ten[- ]?go|"
                           r"46 ?cm|18\.1|guns?|ijn|imperial japanese navy)|(?:battleships?|ijn|imperial japanese navy|"
                           r"ten[- ]?go).{0,60}\byamato\b|(?:sinking|sank|sunk|last (?:voyage|sortie)) of (?:the )?yamato|"
                           r"\bmusashi\b.{0,40}battleships?|battleships?.{0,40}\bmusashi\b|operation ten[- ]?go)"},
    "WW2:idea-seabees": {"phrases": ["seabees"],
                         "pattern": r"\bseabees?\b|naval construction battalions?"},
    "WW2:idea-iowa": {"phrases": ["uss iowa"],
                      "pattern": r"\buss iowa\b|iowa[- ]class|\biowa\b.{0,40}battleships?|battleships?.{0,20}\biowa\b|"
                                 r"\biowa'?s\b.{0,20}\b(?:16|guns?|turrets?)\b|\bbb-6[1-4]\b|"
                                 r"uss (?:new jersey|missouri|wisconsin)\b"},
    "WW2:idea-i400": {"phrases": ["i-400"],
                      "pattern": r"\bi-?400s?\b|sen[- ]?toku|submarine (?:aircraft )?carriers?|aircraft[- ]carrying "
                                 r"submarines?|seiran"},
    "WW2:idea-norden": {"phrases": ["norden bombsight"],
                        "pattern": r"norden (?:bomb ?)?sight|\bnorden\b.{0,40}(?:bomb|ww ?2|wwii)|pickle[- ]barrel"},
    "WW2:idea-willowrun": {"phrases": ["willow run"],
                           "pattern": r"willow run|\bb-?24(?![0-9]).{0,60}(?:an hour|per hour|every hour|factory|ford|"
                                      r"production|assembly)|(?:ford|factory|assembly line).{0,60}\bb-?24(?![0-9])|"
                                      r"liberator.{0,40}(?:ford|factory)"},
    "WW2:idea-gustav": {"phrases": ["schwerer gustav"],
                        "pattern": r"(?:schwerer|heavy) gustav|\bgustav\b.{0,40}(?:gun|cannon|railway|artillery)|"
                                   r"\bdora\b.{0,40}(?:gun|cannon|railway)|80 ?cm.{0,30}(?:gun|kanone|railway)|"
                                   r"(?:railway|rail) guns?.{0,40}(?:nazi|german|hitler|ww ?2|wwii)|"
                                   r"(?:nazi|german|hitler)'?s? (?:super |giant )?(?:railway|rail) guns?"},
}

# Offline regression set: 22 Dec descriptions, real saved titles (on-topic hits AND off-topic traps) from
# jobs/reviews/J6749/api_runs/ and api_runs_2026-12-23/, plus explicit traps from PR #2270 review #8015683402.
ON = {
    "WW2:024": [
        "Why the Soviets Loved the P-39",
        "What it was like inside a P-39 Airacobra",
        "Bell P39 Airacobra",
        "The American Fighter NOBODY Talks About (War Thunder P-39N)",              # saved s_g1_R_eTHI
        "The 'Worthless' P-39s That Saved Guadalcanal's Marines at Dawn",           # saved LZ6sJ4iV4kg
        "The Fighter America Sidelined: Why Nearly Half of All P-39s Went to the Soviets",  # saved NIchoEdTh9k
        "P-39Q-25  13 and 0  Normandy  (War Thunder Air AB)",                       # saved -dZ91ft1vP4
    ],
    "WW2:025": [
        "Hawker Typhoon: Why Its Tail Kept Breaking Off",
        "The RAF Typhoon that hunted tanks at Falaise",
        "New Hawker Typhoon Documentary Film",                                      # saved qexMo-2ZLos
        "RAF Typhoons Fired 60 lb RP-3 Rockets at Every Panzer in Normandy. What Did They Really Hit?",  # saved r3AicEjUXmU
        "Why German Pilots Mistook the Tempest for a Typhoon, and Paid for It",     # saved a9Mf8u6J4rI
        "Why German Tank Crews Couldn't Explain How RAF Typhoons Kept Stopping Them Without Hitting Them",  # saved e8siayS_NeE
    ],
    "WW2:026": [
        "Why a captured Zero locked up at speed",
        "The Akutan Zero",
        "Mitsubishi A6M Zero",
        "Japanese Zero vs Wildcat",
        "A6M2b Zeke over Pearl Harbor",
        "The Zero Was Made of a Metal America Didn't Have, Until It Captured One",  # saved N979FpIDumA
        "Why Japanese Pilots Couldn't Explain Why the P-38 Suddenly Out-Rolled Their Zeros",  # saved _NyVMr5U-HU
        "Why Only One Zero Still Flies On A Japanese Engine",                       # saved Dflf1iFQj3c
        'The "Super-Zero" That Never Made It: Mitsubishi A7M Reppu',                # saved mnb5qMPhjFY
        "Japanese Aces Mocked Heavy American Armor, Until the Zero's Fatal Flaw Cost Them Their Best",  # saved VzdM8dxWJL4
        "Why a Captured Zero's Engine Died in a Dive",                              # saved x5ypltS36c8
        "Four P-38s Went Up Over Guadalcanal. One Was Left to Face Five Zeros",     # saved 16aaJ9cd1y8
        "The Rise and Fall of the Japanese \u2018Zero\u2019 - WWII Fighter Combat Explained",  # saved sWSvmv3o8Gk
        "Fujikawa Maru - Japanese zero's",                                          # saved NchHVNe-KJo
        "It Couldn\u2019t Out-Turn a Zero. It Erased 224 Japanese Aircraft in One Day",  # saved Thotcb0U5Ao
        "The Zero That Crashed in Alaska Gave America the Secret to Beating It",    # saved 1DDU32mKS3A
    ],
    "WW2:027": [
        "Inside the PBY Catalina",
        "How a Catalina found the Bismarck",
        "Consolidated Catalina flying boat",
        "G-PBYA Catalina guided tour (HD)",                                         # saved l9bioK7PAbU
        "The Canadian Trick That Shocked German U-Boats Using the Canso Catalina",  # saved AgK1nsxs_WA
        "The Catalina Crews of the Aleutians: The Forgotten Front of the Pacific War",  # saved G2nmEWDqmDg
        "The Catalina That Had to Rescue Another Catalina",                         # saved YG4wMZaeLIg
        "The Most-Produced Aircraft Engine In History Powered B-24s, C-47s And PBYs \u2014 Nobody Knows Its Name",  # saved 9NmXw2GyYHU
        "Catalina Restoration 40 Years Under the Sea",                              # saved D7T_ju6GgtY
        "What Happened to All 4,051 PBY Catalinas?",                                # saved 5vRsrpOPxqI
    ],
    "WW2:028": [
        "B-17 ball turret",
        "The B-17 Ball Turret Gunner",
        "Inside a B17 Flying Fortress",
        "B-17G Ball Turret",
        "Why B-17s Had a Ball Turret",
        "B-17 Ball Turret as seen in Memphis Belle",                                # saved -8W-CN8uMkA
    ],
    "WW2:029": [
        "Escort Carriers: How Kaiser Built 50 in a Year",
        "Casablanca-class escort carrier",
        "Jeep Carriers of WW2",
        "USS Casablanca - Guide 351",                                               # saved 6WSd0ZJuRHg
    ],
    "WW2:008": [
        "Operation Mincemeat",
        "The Man Who Never Was",
        "How a corpse fooled Hitler: Mincemeat and Sicily",
        "The WW2 Corpse That Fooled Hitler: Mincemeat",
        "Sicily Deception: Mincemeat",
    ],
    "WW2:009": [
        "Operation Pedestal",
        "How SS Ohio Reached Malta",
        "The Malta Convoy that saved the island",
        "How Malta Was Saved by the Tanker Ohio",
    ],
    "WW2:011": [
        "P-51 Mustang: Why It Needed a British Engine",
        "P51 Mustang",
        "The Merlin Mustang",
        "P-51D Mustang over Berlin",
        "How P-51s Escorted Bombers",
        "WW2 Mustangs vs Messerschmitts",
        "RAF Mustang Fighter",
    ],
    "WW2:013": [
        "The Ghost Army of WW2",
        "Inflatable tanks fooled Germany",
        "23rd Headquarters Special Troops",
    ],
    "WW2:017": ["Pearl Harbor: How 6 Battleships Returned to War", "Pearl Harbour attack"],
    "WW2:016": [
        "Battle of the Bulge",
        "Bastogne 1944",
        "The Ardennes Offensive",
        "1944 Battle of the Ardennes",
    ],
    "WW2:007": [
        "Ulithi Atoll",
        "WW2 Floating Dry Docks: Lifting Whole Battleships",
        "Service Squadron 10",
        "How Navy ABSDs Repaired Battleships at Sea",
    ],
    "WW2:idea-bletchley": ["Bletchley Park", "How was Enigma cracked?", "The Enigma Code", "Turing's Bombe"],
    "WW2:idea-atlanticwall": ["Atlantic Wall: building Hitler's coastline", "The Atlantic Wall Had 3 Engineering Flaws"],
    "WW2:idea-redball": ["Red Ball Express: the trucks that fuelled Patton"],
    "WW2:idea-marketgarden": ["Operation Market Garden", "Arnhem 1944", "A Bridge Too Far"],
    "WW2:022": [
        "Yamato: the biggest battleship ever built",
        "The sinking of the Yamato",
        "Battleship Yamato's 46cm guns",
        "Battleship Musashi: Yamato's Twin",
    ],
    "WW2:idea-seabees": ["Seabees: the Navy's fighting builders", "The Seabee who built 111 airstrips"],
    "WW2:idea-iowa": [
        "Iowa-class battleships",
        "USS Iowa's guns",
        "How Iowa's guns worked",
        "USS Missouri",
        "Battleship Iowa",
    ],
    "WW2:idea-i400": [
        "I-400: Japan's submarine aircraft carriers",
        "The I400 submarine",
        "Sen Toku",
        "Why Japan Built the I-400s",
    ],
    "WW2:idea-norden": [
        "Norden bombsight: the pickle-barrel myth",
        "The Norden Bombsight",
        "How the Norden Bomb Sight Worked",
    ],
    "WW2:idea-willowrun": [
        "Willow Run: a B-24 bomber an hour",
        "Ford's B-24 factory",
        "Inside Ford's Factory Building B-24s",
        "Ford Assembly Line for the B-24J",
    ],
    "WW2:idea-gustav": [
        "Schwerer Gustav: the biggest gun ever fired",
        "Heavy Gustav: The 1,350-Ton Cannon",
        "The Gustav Gun",
        "Nazi railway guns",
    ],
}
OFF = {
    "WW2:024": [
        "America Built the P-63 Kingcobra \u2014 So Why Did the Soviets Get 2,400?",  # saved 6s2PhgnTXt0
        "P-390 prototype review",
    ],
    "WW2:025": [
        "Super Typhoon hits the Philippines",
        "Eurofighter Typhoon vs F-35",
        "RAF Eurofighter Typhoon QRA",
    ],
    "WW2:026": [
        "Ground Zero: Japan after Hiroshima",
        "Zero to hero",
        "Coke Zero taste test",
        "Japanese from Zero in 20 Minutes | 5 Beginner Websites + Yomitan on Android",          # saved xY2odt8-uAM
        "Japanese from Zero \u00b7 Ep 17: Breakfast and Drinks | Japanese for Absolute Beginners",  # saved zRFi5onUODU
        "Japanese from Zero \u00b7 Ep 16: At the Noodle Shop | Japanese for Absolute Beginners",    # saved EzFN2aakrnY
        "Learn Japanese from Zero | 50 Essential Patterns & 200 Real-Life Examples",            # saved p-eOEKIjzrA
        "Learn 100 Japanese Words in 22 Minutes | Speak Japanese From Zero",                    # saved mn4XjJC5lOQ
        "Learn 100 More Japanese Words in 22 Minutes | Speak Japanese From Zero (Part 2)",      # saved PUe7zEtGcZM
        "Learn and speak Japanese from zero to Pro level Monday Tuesday challenge",             # saved bt7H1TGIptQ
        "I Tried Learning Japanese with AI (I Restarted From Zero)",                            # saved JZsOGIA8RrY
        "21 Japanese Habits to Get Things Done When You Have ZERO Motivation in 2027",          # saved PeDwbBxc5iA
        "Inside LA\u2019s Japanese Food Stall: Hundreds of Dishes, Zero Chaos",                 # saved TOUDg3VYJp0
        "How Japan's 320 km/h Bullet Train Has Zero Fatalities",                                # saved gjbrNDIkUyo
        "Japanese Mechanics Clean a PCV Valve This Way (Zero Engine Damage)",                   # saved h_BFg5eWiFY
        "The Japanese Method to Modify Nissan GT-R Cats (Zero Check Engine Light & +45 HP)",    # saved VUUlIvi5lyI
        "Street Fighter Alpha 2 Echoes of Zero | Japanese Folklore Rock Remix",                 # saved WTu1U0ZfHyg
        "The Japanese Plane Secret Scientists PROVED Works \u2014 Zero Tearout on ANY Grain",   # saved mggY6JrkU7Q
        "Japanese Engineers Tore Down a Chinese Zero-Turn Mower \u2014 What They Found Inside", # saved mZLzBS2Wxc4
        "Can Japanese Girls Make Their First American Friend with ZERO English?!",              # saved bB0UvL5Eigs
        "Japanese Scrap Car Rebuilt from Zero! Pakistani Mechanics Completely Restore the Damaged",  # saved qsMGV0AfPhw
    ],
    "WW2:027": ["Catalina Island travel vlog", "Catalina Wine Mixer"],
    "WW2:028": [
        "Ball python care",
        "Turret lathe restoration",
        "Memphis Belle (1990) Movie Trailer",
        "B-170 bus route",
    ],
    "WW2:029": [
        "Aircraft carrier landing",
        "Henry Kaiser biography",
        "Battle off Samar: Taffy 3 Last Stand",
        "USS Gambier Bay at Leyte Gulf",
    ],
    "WW2:008": ["Christmas mincemeat pies recipe"],
    "WW2:009": ["Ohio State vs Michigan"],
    "WW2:011": ["2026 Ford Mustang review", "Mustang horses running wild"],
    "WW2:013": ["Ghost of Tsushima army build", "Special Troops Battalion"],
    "WW2:016": ["How to lose belly bulge"],
    "WW2:007": ["Floating dock for lake house"],
    "WW2:idea-bletchley": ["Enigma - Sadeness", "Alan Turing and the Turing test for AI"],
    "WW2:idea-redball": ["Red ball challenge"],
    "WW2:022": [
        "Space Battleship Yamato 2199 opening",
        "Space Battleship Yamato Guns",
        "Space Battleship Yamato Sinking",
        "Yamato Transport delivery",
    ],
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
