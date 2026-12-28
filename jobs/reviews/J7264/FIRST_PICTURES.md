# J7264: first pictures of every film with a date

Claude Code covering (claudecode), 27–28 Dec 2026. Read from the finished files on the NAS only, never a public video. Stills at 0, 1, 2, 3, 5, 8 and 10 s, scaled to 360 px wide (phone size) and looked at frame by frame. Captions read for the first 15 s. Pass line: subjectSeen ≤ 3 s, subjectNamed ≤ 10 s. No film changed. GBP 0. Stills are kept in `~/_desk/J7264cc/<film>/` on the Mini.

Two helper agents (forks of this session) read the WW2 and HOS films. I checked both WW2 misses myself against the stills (022 sheet + 80-G-325953 at 22 s; 028 sheet at 0–10 s).

## Summary

| # | Film | Airs | subjectSeen | subjectNamed | Result |
|---|---|---|---|---|---|
| 1 | FOH 019 P-38 | 2 Jan | 0.0 s | 0.0 s on screen (4.98 s spoken) | PASS |
| 2 | FOH 022 Yamato | 5 Jan | 20.5 s (a ~1 % silhouette from 0.0 s) | 0.10 s spoken | **MISS on seen**: swap shots 1 and 3 |
| 3 | FOH 028 Ball turret | 9 Jan | 7.96 s | 7.96 s on screen (12.16 s spoken) | **MISS on seen**: start N12594 at 0.00 s |
| 4 | HOS 013 Evolution | 31 Dec | 0 s (evolution), 1 s (Darwin) | ~0.5 s | PASS (the letter in the title is not seen by 10 s; see the note) |
| 5 | Orbit 029 Betelgeuse | 6 Jan | 10.1 s disc / 14.0 s labelled | 6.54 s spoken | **MISS on seen**: labelled CGI at 0–6.12 s |
| 6 | HOS 137 cut_v03 | 21 Jan | 0 s | ~1 s (spoken + on screen) | PASS |

Each fix below changes pictures only. The sound stays as it is. Every one of them needs a new cut, and for already-scheduled uploads (022, 028, 029) a new upload or a Studio edit. That is the Chief's call.


## 1. FOH 019 P-38 — PASS
- Cut: /Volumes/data/studio-live/ww2/02_Video-Projects/019_P38-Lightning-Twin-Booms-Compressibility-Dive/07_Edit/J6717-cut-v02b/p38_cut_captions_v02.mp4, sha256 ad736d50a12e (v02b, PACKAGE_MANIFEST_v02b + upload 25 Dec). Captions ww2_019_en-GB_v02b.srt.
- subjectSeen 0.0 s: side view of a P-38 on grass, twin booms, tail number, about 45% of frame width; same photo with a slow move through 10 s. Clear at phone size.
- subjectNamed 0.0 s on screen (lower-left label "Early P-38 Lightnings, 1942"); spoken "P-38 Lightning" in caption 2, 4.98 s.
- Before: nothing; the subject is the first frame.

## 2. FOH 022 Yamato — MISS on seen (borderline; Chief to rule), named PASS
- Cut: /Volumes/data/studio-live/ww2/02_Video-Projects/022_Yamato-Battleship-46cm-Guns-Operation-Ten-Go/07_Edit/J6626-cut-v02/yamato_cut_v02.mp4, sha256 0a5a3f8b3a54. Captions ww2_022_en-GB_v01.srt.
- 0.00–10.29 s 80-G-313714: the ship is a dark silhouette mid-left with a bomb splash beside her. Hull spans about 235 of 1920 px (≈12% of frame width) and ≈90 of 1080 px high (≈8%); the ship itself covers roughly 1% of the frame area. At phone size she is a ~45 px smudge: readable as "a warship under attack", not as a battleship, let alone Yamato.
- 10.29–20.50 s L42-09.06.02: hazy long shot, ships are specks on the horizon (smaller still).
- 20.50 s 80-G-325953: overhead Yamato filling the frame width, turrets and smoke, unmistakable. subjectSeen = 20.5 s (or 0.0 s if a small silhouette counts).
- subjectNamed 0.10 s spoken ("How was the Yamato sunk?").
- Fix, pictures only: swap the pictures in shot 1 and shot 3. 0.00–10.29 s → 80-G-325953; 20.50–28.54 s → 80-G-313714. Use counts unchanged (80-G-325953 2: other use 509.17 s; 80-G-313714 2: other use 216.62 s), both well over 60 s apart. Narration over 0–10.3 s ("How was the Yamato sunk? … carrier aircraft descended … toward her hull") fits the overhead shot. Keep each photo's own label. No later shot moves.

## 3. FOH 028 Ball turret — MISS on seen (8.0 s), named PASS
- Cut: /Volumes/data/studio-live/ww2/02_Video-Projects/028_B-17-Ball-Turret-Gunner/07_Edit/J7182-cut-v02/ball_turret_cut_v02.mp4, sha256 cd0f4774e58f. Captions ww2_028_en-GB_v01.srt.
- 0.00–7.96 s N19203: aerial of the St Nazaire raid (town, smoke, coast), label "St Nazaire raid, 1943". No turret, no aircraft.
- Turret arrives at 7.958 s (frame 191; 7.9 s still aerial, 8.0 s turret): N12594 close-up of a B-17 ball turret with gunner, title text "B-17 ball turret" and label. subjectSeen = 7.96 s.
- subjectNamed 7.96 s on screen ("B-17 ball turret"); spoken "hangs a ball" 12.16 s.
- Fix, pictures only: start N12594 at 0.00 s instead of 7.958 s, so it runs 0.00–15.42 s as one shot (still 2 uses; other use 384.29 s). N19203 (St Nazaire aerial) then drops to 1 use (774.46 s). If 15.4 s on one still is too long, the cleared alternative for 0.00–7.96 s is N28581 "B-17 ball turret gunner, North Africa, 1943" — but it is already at 15.42 s, so that breaks the 60 s spacing; I do not recommend it. The narration at 3.38 s ("Twenty thousand feet over St Nazaire") would then sit over the turret.


## 4. HOS 013, "Evolution: The Letter That Forced Darwin to Publish" (airs 31 Dec 18:00Z, bJkyjRru668)
- File: /Volumes/data/studio-live/History Of Science/02_Video-Projects/013_Darwin-Wallace-Evolution/08_Master-Cut/cut_v02/hos_013_cut_v02.mp4, sha256 64eaed393789 (matches the Ben-approved v02 hash in POST_UPLOAD_RECORD_v01.json).
- Captions: HOS repo 11_Upload-Package/Captions/hos_013_cut_v02.en-GB.srt.
- 0 s: a study desk, an open notebook with a branching tree-of-life sketch, a row of finches with labels, a candle and a quill. No person and no words yet.
- 1–3 s: the same desk plus a round Darwin portrait inset (top right) and a lower-third reading "Charles Darwin (1809–1882) — naturalist".
- 5 s: label "LOCKED AWAY"; a hand puts a red notebook in a drawer and turns the key.
- 8–10 s: hands sorting dark bird specimens on a desk.
- Captions 0–15 s: "Why did Charles Darwin work out how life changes over time, and then lock it in a drawer for twenty years?" (0.00–7.07); "…a few unlabelled birds, eight years of barnacles, and one letter from the other side of the world forced…" (7.90–17.76).
- subjectSeen: Darwin at 1 s (portrait and name card); evolution at 0 s (tree sketch and finches). subjectNamed: "Charles Darwin" spoken at about 0.5 s and written at 1 s; "how life changes over time" at about 1.5–3 s (the word "evolution" is not spoken in the first 15 s).
- The letter named in the title is not seen in 0–10 s. It is first spoken at about 13–15 s ("one letter").
- Verdict: PASS (Darwin and evolution: seen ≤3 s, named ≤10 s). Note for the Chief: if "the letter" counts as the subject, it misses both lines. This fork did not look for a cleared letter picture in the time it had. No change proposed.

## 6. HOS 137 cut_v03, "Accidental Inventions: 5 Mistakes That Worked" (airs 21 Jan)
- File: /Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/07_Edit-Project/cut_v03/hos137_cut_v03_silent_bed.mp4, sha256 6d6997a8de1d. This is the only picture file in cut_v03; there is no muxed master.
- Title from HOS repo 11_Upload-Package/PACKAGE_MANIFEST.json. Captions: cut_v03/hos137_long_en_gb_v03.srt.
- 0 s: an engineer's hand beside a valve oscilloscope showing a green heartbeat trace, and a small circuit board on the bench (mistake 1, the pacemaker).
- 1–3 s: the same shot plus small serif words at the top, "FIVE LAB MISTAKES". At 360 px they are thin and only just legible.
- 5 s: a wider 1950s workbench with a coil board, an oscilloscope with a sine trace and a notebook.
- 8 s: a crazed but intact glass flask, a small stove and an apparatus (shatterproof glass).
- 10 s: a petri dish with a blue mould colony and an open notebook (penicillin).
- Captions 0–15 s: "How did five laboratory mistakes survive the rubbish bin and remake the modern world?" (0.10–5.57); "From a beating heart to shatterproof glass and life-saving mould, five lab mistakes saved millions, starting in Buffalo." (6.44–14.38).
- subjectSeen: 0 s (a lab bench with the heartbeat experiment, the first of the five mistakes). subjectNamed: "five laboratory mistakes" spoken at about 1–2 s and written at 1 s.
- Verdict: PASS (seen ≤3 s, named ≤10 s). Minor: the "FIVE LAB MISTAKES" words are hard to read at phone size, but the spoken line carries the name anyway. No change proposed.
- Note for 137: the only cut_v03 file is a picture bed without sound, so the spoken times come from the v03 captions.

## 5. Orbit 029, Is Betelgeuse About to Explode? (airs Wed 6 Jan 2027 18:00Z): MISS on seen, PASS on named

- **File checked:** `/Volumes/data/mac-mini-archive/youtube-staging/029/029_Betelgeuse_full_rough_v03b.mp4` (the uploaded master, SHA-256 `54e04d3bfcb4…`). Ben's Studio trim (J7073) cuts 22.000 to 37.300 s, so 0 to 22 s on YouTube is the same as this file. Captions: `11_Upload-Package/Captions/betelgeuse_long_v03b_en-GB.srt`. Shot rows: `07_Edit-Project/full_rough_v03b_pack/betelgeuse_full_v03b_assembled.csv`.
- **Stills at 0, 1, 2, 3, 5 s:** ESO/Tafreshi time-lapse of the VLT Auxiliary Telescopes under a starry sky with Orion. Seen from the southern hemisphere, Orion is upside down. Betelgeuse is a small orange dot near the horizon, with no marker or label. At phone size (360 px) a viewer cannot pick it out from the other stars.
- **8 and 10 s:** `orion_over_paranal.mp4`, the Orion Nebula and a telescope dome (6.12 to 10.06 s). Betelgeuse is not distinguishable.
- **10.06 s:** `sphere_jan.jpg`, the ESO/Montargès SPHERE image of Betelgeuse's disc (an orange blob, no label).
- **13.96 s:** `code_graphic_029_r03_r04_promise_v01.mp4`, CGI Orion with the orange label "Betelgeuse". **This is the first frame where the star the title names can be recognised at phone size.**
- **subjectSeen = 10.1 s** (the disc, unlabelled; the narration names it at 11.76 s), or **14.0 s** if you count only a labelled star. Pass line 3 s: **MISS**.
- **subjectNamed = 6.54 s** (caption "So is Betelgeuse about to explode?"; no on-screen word before that). Pass line 10 s: **PASS**.
- **Before the subject:** a starfield and telescopes. The words "the orange star on its shoulder" (0.08 to 3.86 s) point at a star the picture never marks.

**Fix (pictures only, no sound change):** from **0.000 to 6.120 s** (row 1, `orion_rise_vlt.mp4`), use the labelled CGI Orion with "Betelgeuse" from `code_graphic_029_r03_r04_promise_v01.mp4`. It is the film's own code graphic and matches the words "the orange star on its shoulder" exactly. Use count: 2 in the cut list (13.96 to 22.00 and 25.54 to 36.94). Ben's Studio trim removed the second use, so it airs once, and would air twice after this change. `orion_rise_vlt.mp4` still airs at 522.26 s, so the shot is not lost.
- **Catch:** the same graphic then comes back at 13.96 s, about 8 s later. If the Chief wants no repeat, the second choice is `sphere_jan.jpg` at 0 to 6.12 s (ESO, already cleared, 3 uses now at 10.06, 55.0 and 67.5 s, so 4 after). But it carries no label, so it is only recognisable once named. Either fix would mean a new upload or Studio work on the scheduled video vP1BbqZ_dnM. That is a Chief decision; I have not changed anything.
