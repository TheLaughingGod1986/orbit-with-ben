# J7840 independent review checkpoint — 2 January 2027

Codex covering. Review unfinished; no PASS, film score or UAT approval.

Exact candidate: WW2 036 NAS 07_Edit/J7839/first_cut_v01/c47_first_cut_v01.mp4. Producer receipt identifies SHA-256 530fa60cdd5394c304102197fc35d2b8c31875d1999d856b28fe1c9eb3c58a1a; hash not independently recomputed yet. Build records remain in open ww2 PR 933, stacked on PR 931.

Independently extracted and inspected frames at 0, 75, 190 and 425 seconds. At 0 the C-47s are prominent and named by the rendered label. At 75 the aircraft are airborne, while the label says “Striped C-47s taxiing, evening (USAAF film)”. Replace that label with “C-47s in flight (USAAF film)” wherever that source window recurs; verify the source provenance before retaining any evening claim. At 190 the image is sea and a coastline corner, while its label promises invasion ships. Select an existing source interval that actually shows the ships, or accurately relabel the coast view after checking provenance. No new narration needed.

Independent sfx_kit.py mix measurement on the NAS master: PASS, -15.4 LUFS, true peak -1.5 dBTP. Tool-only sound check; no listening or motion perception claimed. QR visible at 425 seconds, but independent decoding not complete: system Python has no cv2. Producer reports zxing-cpp successful decoding; locate that environment and repeat from rendered frames.

Read all 187 sidecar caption cues. Story starts at 5.42s; questions at 49.64 and 53.10s; last question settled at 708.138s (“His account never settles it”), reinforced by seven steeples at 731.198s. Airgood is followed across the film, with Rice/Prindible comparison in the middle. Fuel tanks and church steeple are planted and return. This is a captions-only narrative reading, not proof of spoken accuracy.

Recomputed shot-group duration from NAS PIECES_v01.json: maximum 12.32s at shot 34. Producer describes three changing diagram stages, longest 8.43s; inspect those stages before deciding longestPicture and assigning picture points. Do not copy the producer's 11.32s figure uncritically.

Remaining: independent hash/full decode, muxed captions comparison and caption wording spots noted in PR 933, QR decode, full picture sampling including diagram stages and repeat/source checks, then five-point rubric row in film_scores.json and film_score.py. Exact picture fixes above must be resolved even if numeric score reaches eight. Keep UAT unset until review and fixes complete. No spend, upload or live changes.

This is a clean checkpoint for a review estimated at 50 minutes, beyond one unattended run. Resume J7840 only; do not mark it done.
