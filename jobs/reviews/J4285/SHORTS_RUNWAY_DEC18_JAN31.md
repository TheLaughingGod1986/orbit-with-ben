# Orbit With Ben: Shorts runway and slot-collision audit, Fri 18 Dec 2026 to Sun 31 Jan 2027

Job `J4285` (from `J4274`, URG-OWB-NOV-2a; Rule 34 item 5). Written by Claude Code (worker `claudecode`), 1 Dec 2026.
Read-only: £0 spent, nothing written to YouTube, no uploads, no schedule moves, no other job's hold touched.
Contains no private analytics figures from `J4269`. Everything below is a proposal for the Chief. Nothing here moves a slot.

Sources: `00_Brand/Channel-Setup/social/UPLOADS.json` (main at the time of writing), `05_Analytics/owb/UPCOMING_SHORTS_GATE.md`
(written 1 Dec 06:41 London), `jobs/queue.json` (job bodies plus history rulings), `studio/plan.json`, `studio.py board`,
`10_Shorts/` folders for 033, 034 and 064, and `OWB UAT/` on the NAS.

## 1. The rules being checked

- **Cadence** (AGENTS.md, "Weekly publish cadence"): 4 Shorts a week, **Mon, Wed, Fri and Sat at 11:30 London**. Never two Shorts on one day.
  Fill gaps only with ready approved cuts; never use placeholders.
- **Parent first:** a Short never airs before its parent long is public.
- **Rule 35 (same subject):** never three Shorts in a row on one subject. Two Shorts on the same subject need at least one Short on
  another subject between them, or **two** between them if the earlier one stayed-to-watch below the channel median. Whether the earlier
  Short fell below the median can only be read once it has aired, so every "one between" pairing below is marked *conditional*.
- **Window:** 18 Dec to 31 Jan has **26 cadence slots** (8 in December, 18 in January).

## 2. Inventory

### 2a. Already on YouTube, Private and scheduled, inside the window

| Slot (11:30 London) | Video | Film / subject | Booked by |
|---|---|---|---|
| Fri 18 Dec | `McBNig_XScA` *How Would You Light a Fire on Titan?* | 032 Titan | `J3812` (done 26 Nov) |
| Sat 19 Dec | `v6euXX2omz4` (028 opening, Test A v04) | 028 Gliese 710 | `J3123` (moved from 2 Dec, 19 Nov) |
| Mon 21 Dec | `yDwDH-MV2wc` *Is Titan Just a Dry Desert?* | 032 Titan | `J3889` (done 27 Nov) |

No Short is scheduled after **Mon 21 Dec**. The two scheduled Shorts just before the window are relevant to spacing: `BXSoBnyiTNg` (029 Betelgeuse,
Mon 14 Dec) and `f17XCtUmN-g` (028 Gliese, Wed 16 Dec). The parents of all three in-window Shorts are already public
(032 `T3cBBss1F60`; 028 `F-jImX5h7ws`).

### 2b. Approved by Ben, not yet uploaded (blocked or open upload jobs)

"Current slot" is the latest ruling in the job history. Several job titles still show the slot from before the ruling (see section 5).

| Job | Short | Parent long (planned public) | Current slot | Status of package and hold |
|---|---|---|---|---|
| `J2896` | 033 Uranus Short 1 v02, Test A opening (21-year winters) | 033 Uranus `oASsmqZfWU4` (Wed 9 Dec 18:00) | **Fri 18 Dec** (title; kept by the 19 Nov ruling) | Package built, dry run PASS. Waiting for the parent to go public (check 9 Dec 18:05Z) |
| `J2895` | 033 Uranus Short 2 v02 (landing on an ice giant) | 033 Uranus (9 Dec) | **Wed 23 Dec** (19 Nov ruling; title still says Sat 19 Dec) | Package built, but the dry run was for 19 Dec. Waiting for the parent |
| `J3066` | 034 Pluto Short 1 v02, Test A opening (frozen heart) | 034 Pluto `jaAIgi5WuSM` (Sun 13 Dec 18:00) | **Mon 21 Dec** (title; kept by the 19 Nov ruling) | Package built, dry run PASS. Waiting for the parent (check 13 Dec 18:05Z) |
| `J3065` | 034 Pluto Short 2 v02 (water-ice mountains) | 034 Pluto (13 Dec) | **Sat 26 Dec** (19 Nov ruling; title still says Wed 23 Dec) | Package built, but the dry run was for 23 Dec. Waiting for the parent |
| `J4290` | 034 Pluto Short 3 v01 (*Was Pluto a Frozen Fossil Where Nothing Changes?*) | 034 Pluto (13 Dec) | **Wed 23 Dec** (title; Ben OK'd 1 Dec via `J4113`) | Open. Listing package not built yet |
| `J3964` | 064 Short 1 v03 (*Why Does Water Ice Survive 430°C Heat on Mercury?*) | 064 Every Planet (Wed 16 Dec, **not scheduled**; Ben's watch due Fri 11 Dec) | **Wed 23 Dec** (title and manifest) | Package dry run PASS. Waiting for the 064 long to be scheduled and for Chief to merge PR #1419 |
| `J4102` | 064 Short 2 v01 (*Why Is Venus 464°C While Uranus Drops to −224°C?*) | 064 Every Planet (16 Dec, not scheduled) | **Wed 30 Dec** (manifest; title still says 23 Dec) | Package dry run PASS. Waiting for the 064 long and for Chief to merge PR #1453 |

**7 approved cuts not yet booked.**

### 2c. Built but not yet approved, and other work in progress

| Job | Short | State | Counts as runway? |
|---|---|---|---|
| `J4282` | 033 Short 3 v01 `033_short03_blue_green_v01` (26.88 s) | Short gate PASS. Parked for Chief Short PASS, then needs Ben's watch | Only after Chief PASS **and** Ben OK |
| `J4005` | Dated-event Short (Geminids) | Script approved. Waiting for Chief to set up the VO and assembly job. Ben's watch card is due by Tue 8 Dec | **No.** The Geminids peak 13–14 Dec, so a dated Short has to air before 18 Dec |
| J01 Journey (`ileYnHpLLCU`, Tue 8 Dec), sleep film (`13q4_EoLEN4`, Sat 12 Dec 21:00) | These format-test films have no Shorts built (no `10_Shorts/` content) | No |
| January search-led longs (from Sun 10 Jan, `studio/plan.json`) | Shorts "from the same clusters" are planned, but none is scripted or built | No |

## 3. Slot collisions among the blocked upload jobs

| Date | What is claiming the slot | Type |
|---|---|---|
| **Fri 18 Dec** | `McBNig_XScA` (032 Titan, **already scheduled**) and `J2896` Uranus Short 1 | Booked slot against a planned Short. `J3812` booked Titan onto 18 Dec on 26 Nov, after the 19 Nov ruling had given 18 Dec to Uranus Short 1 |
| **Mon 21 Dec** | `yDwDH-MV2wc` (032 Titan, **already scheduled**) and `J3066` Pluto Short 1 | Booked slot against a planned Short. `J3889` booked it on 27 Nov, after the 19 Nov ruling had given 21 Dec to Pluto Short 1 |
| **Wed 23 Dec** | `J2895` Uranus Short 2, `J3964` 064 Short 1 and `J4290` Pluto Short 3 | Three planned Shorts in one slot |

No collision on 19 Dec (028, booked), 26 Dec (`J3065` alone) or 30 Dec (`J4102` alone).
If the jobs ran exactly as their briefs say, `J2896` and `J3066` would schedule a second Short on a day that already has one (a Never-list breach),
and two of the three Shorts on 23 Dec would do the same. Every one of these jobs needs a slot from the Chief before its hold releases.

**Parent-first risks:**
- `J3964` and `J4102` depend on the 064 long being public by Wed 16 Dec. It has no YouTube id or publish time yet; its master is in `J4288`, with Ben's watch due Fri 11 Dec.
- The register has **no `publishAt` for the 033 (`oASsmqZfWU4`), 034 (`jaAIgi5WuSM`) or J01 (`ileYnHpLLCU`) longs**. Their air dates
  come from the board and job text only. The board shows the 033 long's upload claim `J2986` as STALLED. Whoever releases `J2895`/`J2896`
  must read back the parent's privacy and publish time live, not from the register.

**Rule 35 checks on what is booked now:** 028 (16 Dec), Titan (18), 028 (19), Titan (21). Each same-subject pair has exactly one Short
between them. That is conditional: if `f17XCtUmN-g` (16 Dec) or `McBNig_XScA` (18 Dec) stays below the median, the pair breaks the "two between" clause.
This is a readout for the Chief nearer the time. Nothing has to move now. Also note that 064 Short 2 is about Venus **and Uranus**, so it should not sit next to a Uranus Short.

## 4. A collision-free order for the Chief to consider (not applied)

Constraints: the three booked Shorts stay where they are; each Test A opening Short comes before its film's other Shorts; parents are public; no subject back to back.

| Slot | Short | Job |
|---|---|---|
| Fri 18 Dec | Titan, strike-match fire (booked) | — |
| Sat 19 Dec | 028 opening (booked) | — |
| Mon 21 Dec | Titan, dry desert (booked) | — |
| Wed 23 Dec | 033 Uranus Short 1, Test A opening | `J2896` (from 18 Dec) |
| Fri 25 Dec | 034 Pluto Short 1, Test A opening | `J3066` (from 21 Dec) |
| Sat 26 Dec | 064 Short 1, Mercury ice (only if the 064 long is public) | `J3964` (from 23 Dec) |
| Mon 28 Dec | 033 Uranus Short 2 | `J2895` (from 23 Dec) |
| Wed 30 Dec | 034 Pluto Short 2 | `J3065` (from 26 Dec) |
| Fri 1 Jan | 064 Short 2, Venus vs Uranus (only if the 064 long is public; Pluto sits between it and Uranus Short 2) | `J4102` (from 30 Dec) |
| Sat 2 Jan | 034 Pluto Short 3 | `J4290` (from 23 Dec) |
| Mon 4 Jan | 033 Short 3 blue-green, **only if** Chief PASS and Ben OK | `J4282` |
| Wed 6 Jan onward | **empty: no ready approved cut** | — |

If the 064 long misses 16 Dec, take out 26 Dec and 1 Jan and close up the rest without putting Pluto next to Pluto: Uranus 1 (23), Pluto 1 (25), Uranus 2 (26), Pluto 2 (28), then
033 Short 3 if approved (30), then Pluto 3 (1 Jan). Without 033 Short 3, 30 Dec stays empty and Pluto 3 airs on 1 Jan.

## 5. Register and brief issues for the Chief

1. Job titles show slots from before the 19 Nov ruling (`J3123`/Rule 35): `J2895` (says 19 Dec, ruled 23 Dec), `J3065` (says 23 Dec, ruled 26 Dec)
   and `J4102` (says 23 Dec, manifest 30 Dec). A worker reading only the title would aim at the wrong slot.
2. `J2895` and `J3065` dry runs used the old slots (19 Dec and 23 Dec). Their `PACKAGE_MANIFEST.json` publish times need re-checking against whatever slot the Chief chooses.
3. `J4290` (034 Short 3) was added on 1 Dec with Wed 23 Dec, which was already claimed twice. It needs a slot before its package is built.
4. `UPLOADS.json` has no `publishAt` for longs `oASsmqZfWU4` (033), `jaAIgi5WuSM` (034), `ileYnHpLLCU` (J01) or `BLCuJ4EKic4` (032 opening Short,
   Wed 2 Dec per the gate file). This doesn't affect the window, but the register can't serve as the source for parent-first checks.

## 6. Runway and the run-out date

- **Supply:** 26 slots. 3 are booked and 7 approved cuts are unbooked, so **10 slots can be filled** (11 if 033 Short 3 gets Chief PASS and Ben's OK).
- With the order in section 4, **the last ready approved Short airs Sat 2 Jan 2027**. **The first slot with no cut is Mon 4 Jan 2027**
  (Wed 6 Jan if 033 Short 3 is approved). After that, **16 of the 26 slots** (15 with 033 Short 3) have nothing, running to Sat 30 Jan.
- **If the 064 long slips** past 16 Dec, its two Shorts drop out. The first empty slot becomes **Wed 30 Dec 2026** if 033 Short 3 is not approved
  (or Sat 2 Jan if it is).
- **Against the readouts:** supply covers the **30 Dec** readout only if the 064 long is public on time. It does **not** reach the **24 Jan**
  readout or **31 Jan**.
- The first January search-led long goes public Sun 10 Jan, so its first Short could air on Mon 11 Jan at the earliest, and none is built yet.
  So **4 to 9 Jan (four slots: Mon 4, Wed 6, Fri 8, Sat 9) can only be filled** from unmined chapters of finished longs 021–034, cuts from the
  format-test films (J01, sleep film, 064), or a dated-event Short (Rule 16). Under Rule 34 item 5, those are the sources to use;
  single-question longs are not restarted to feed Shorts.

**One-line warning prepared for Ben (Rule 34 item 5; the Chief decides whether and when to send it):**

> Orbit's approved Shorts run out after Sat 2 Jan 2027: from Mon 4 Jan, 16 of the 26 Short slots to 31 Jan have no approved cut (from Wed 30 Dec if the 064 Every-Planet film misses 16 Dec).

## 7. What the Chief needs to decide (worker cannot)

1. Final slots for `J2896`, `J3066`, `J2895`, `J3065`, `J3964`, `J4102` and `J4290` (section 4 is one option), recorded in each job before its hold releases.
2. Whether and when to send the run-out line to Ben.
3. How many new Shorts to cut from finished longs or the test films for 4 Jan to 31 Jan. Each `J4282`-style cut adds one slot. The 4 to 9 Jan gap needs at least
   four approved cuts by about 30 Dec so they can be packaged and booked in time.
