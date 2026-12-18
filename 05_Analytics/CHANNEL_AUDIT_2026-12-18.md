# Audit of all three channels: where a fix can still help (18 Dec 2026)

Ben, 18 Dec 2026: "Great can we audit all our channels and audit where we can" (after the day's trims and click fixes).

**Data:**
- the Studio reach reads (`05_Analytics/<channel>/studio_ctr.json`) now, compared with the read of about 4 Dec;
- the 18 Dec analytics snapshots;
- the first-day checks;
- the thumbnail ledger;
- Field Order History's dated Studio reads.

## 1. The main finding: YouTube is barely showing our older films

| Channel | Older long films (over ~3 weeks live) | Showings each in the last two weeks |
|---|---|---|
| Orbit | 19 | 0–3 |
| History of Science | 8 | 0–3 |
| Field Order History | pilots and early films | a handful (dated reads) |

- Only films in their first couple of weeks get shown, and then only tens to a few hundred times.
- Changing the title, thumbnail or description of a film nobody is shown changes nothing a viewer sees.
- So the real levers are:
  - each new film's first 48 hours (packaging locked before upload);
  - the few films YouTube is testing right now.

This matches the December plan: the breakout tests (Field Order History), the format tests (Orbit), and the 24 Dec readout, which also decides the Orbit and History of Science January plans.

## 2. Films being shown right now, and what's being done

| Film | Showings / click | Action |
|---|---|---|
| FOH Mosquito `9YeKm3e2xto` | 298 lifetime, about 200 in two days (Suggested), 1.0% | J6348: colour NO GUNS thumbnail plus the plane's name in description line 1, after its control window closes (19 Dec 08:05Z) |
| FOH Higgins Boat `FY9D-R2ORPo` | 400, 1.5%, avg viewed 48.7% | J6349–J6351: new WOODEN BOAT / no-words thumbnail, single swap |
| Orbit Journey `ileYnHpLLCU` | 210 in two weeks, 2.4% | Opening trimmed 11 Dec (J5489). Thumbnail test T040 runs to about 22 Dec. Wait for it. |
| Orbit Magnetic Field `G5uMANXHtNU` | 128 in two weeks, 3.1% | Test T021 finished about 16 Dec but was never read back. **Read back** (job below). |
| Orbit Pluto `jaAIgi5WuSM` | 61, 0 clicks | Test T044 runs to about 20 Dec. The 7-day check acts if it is still 0%. |
| Orbit sleep film `13q4_EoLEN4` | 56, 1.8% | December format test. Left alone until its 14-day readout. |
| Orbit Every Planet `7WOH8YGkPgU` | 32 in 1.5 days, 0 views | Format test. The 48-hour read is commissioned for 18 Dec 18:05Z (J6222) and test T045 is running. The first-day process acts on it. |
| Orbit Star Enters `F-jImX5h7ws` | 26 in two weeks, 0% | Test T054 finished about 13 Dec but was never read back. **Read back** (job below). |
| HOS Franklin, Newton, Willow | 69 / 37 / 26 in two weeks, at 7.3% / 10.8% / 15% | Click rates are healthy; the problem is volume, not packaging. Nothing to change. The Willow jump on 17 Dec (+31 views, ~89% watched, not from YouTube surfaces) gets its source read on 20 Dec. |
| FOH Stuka, Dambusters, Hobart's, Torpedoes | test films | Held by Ben's 16 Dec breakout plan until 24 Dec (Stuka: J6343). |

## 3. Retention trims

Done earlier today (`jobs/reviews/J6347/CHIEF_RULING.md`): Saturn (J6346) and Periodic Table (J6347). No other long passes the rule's floor with a placeable drop.

## 4. Housekeeping found

- Three thumbnail tests finished but were never read back: T021 Magnetic Field, T054 Star Enters, and T010 `vP1BbqZ_dnM`.
- Until they are read back, those films can't get a new test, and the ledger's "data decides the default" verdict misses them.
- One Studio job reads them back.

## 5. Not changed, and why

- **Shorts are never trimmed.** Their Related video, description link and frame-0 checks run in the weekly audits and pre-air gates.
- **Descriptions:** the Field Order History films that are live and outside the test hold start line 1 with the searched name, except Mosquito (being fixed). The Torpedoes relaunch (J5075) is part of the plan.
- **No new thumbnail tests on films getting 0–3 showings.** Studio would end them "not enough impressions", as it did nine times on Saturn, Venus and Periodic Table.

Read-back job: J6352.
