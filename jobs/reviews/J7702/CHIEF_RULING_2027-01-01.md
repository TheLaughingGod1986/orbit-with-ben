# J7702 Chief review — 1 January 2027, Chief review sweep

FIX. WW2 033 P-40 first cut v02 stays off Ben's watch.

Exact file: `/Volumes/data/studio-live/ww2/02_Video-Projects/033_P-40-Desert-Fighter/07_Edit/J7701/first_cut_v02/p40_first_cut_v02.mp4`
SHA-256 `488a4d7f79eed19cbb4a5012ef23fac9f8afa0d788edd5cf81d01890445024dd`, 103,014,384 bytes. Hash read back on this sweep.

Gemini's independent check is in OWB PR #2524 head `b24b1140db005051a2f7f1f00cd57911908e2468`. The submitted score is 10/10 ready, with First Look and Loud Enough recorded as passes. That score does not waive the two diagram-mask defects. Both are visible on the rendered frames. This ruling looked at stills and does not claim a listen.

Checked on the master:

- At 4:16.5 s, piece p044, shot 34, diagram D3 "The report moves upward": the box "16 Sep 1943 / Maj. Gen. House / Letter" has a black diagonal arrow leaving its right edge and ending in blank parchment, with half an arrowhead. `diagram_stages_v01.py` sets `D3_1 = [(880, 300, 2560, 1440)]`, which leaves the arrow stub.
- At 9:13.5 s, piece p086, shot 69, diagram D4 "The file waits": a short black horizontal arrow stub leaves the Operations Division folder, and the bottom caption is sliced mid-word to "Reply awaited from Eisenhower's h". Shot 69 stage 0 is `[(900, 300, 2560, 1440)]`.
- Opening frame at 0.04 s is a full-bleed Curtiss P-40, labelled "Curtiss P-40 Warhawk, 99th Fighter Squadron, 1943".

Do not waive these and do not stage v02 on Ben's watch.

## Required correction

Make a bounded v03. No new narration, no new voice spend, GBP 0. Do not overwrite v02. Keep `p40_mix_v02.wav` and `captions_v01.srt`.

1. In `diagram_stages_v01.py`, change `D3_1` from `[(880, 300, 2560, 1440)]` to `[(754, 300, 2560, 1440)]`, so the orphaned arrow on p044 is covered and Box 1 stays whole.
2. Change shot 69 stage-0 mask from `[(900, 300, 2560, 1440)]` to `[(805, 300, 2560, 1440), (130, 1220, 1200, 1320)]`, so the arrow stub and the full bottom caption "Reply awaited from Eisenhower's headquarters" stay hidden until the "October" stage. Do not slice the caption, and do not cover Folder 1.
3. Re-render only pieces p044 and p086, then remux with the unchanged mix and captions. Leave the other pieces bit-for-bit. Write v03 beside v02, with its SHA-256.
4. Text only: add G12's Commons Source/Author field to `03_Picture/J7699_SEARCH_PROVENANCE_v03.md`. The J7701 handoff already records Artist USAAF and Credit "WII in color (archived); USAF Historical Research Agency via airfields-freeman.com". Keep the on-screen label as "Bell P-39 Airacobra", not P-39N.
5. Return v03 with the two repaired frames checked, loudness, and decode. Do not merge OWB PR #2524 or WW2 PR #856. Do not put v03 on Ben's watch. Park it for Chief review. Do not upload and do not set a date.

OWB PR #2524 and WW2 PR #856 stay unmerged.

