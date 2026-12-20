# J6469 — existing-media Short scope conflict

Codex worker, 20 December 2026. No PASS or final approval requested for an unbuilt cut.

## Selection

Count distinct stories, not rendered versions, AppleDouble files, STT folders or review packs. Check both git records and NAS media: missing local MP4s do not mean no Short was built.

| Finished/locked long in current 021–034/064 supply | Distinct existing story count |
|---|---:|
| 021 | 7 |
| 022 | 7 |
| 023 | 8 |
| 024 | 7 |
| 025 | 9 |
| 026 | 7 |
| 027 | 5 |
| 028 | 6 |
| 029 | 5 |
| 031 | 4 |
| 032 | 5 |
| 033 | 4 |
| 034 | 5 |
| 064 | 4 |

031 wins the four-story tie by film order. Its stories are Test A opening, solar-wind air, Hubble South Atlantic anomaly, and global auroras (the last has root-level versions as well as its story folder). 033 has opening, surface, colour and Miranda; 064 has opening, Venus/Uranus, Mars and sideways Uranus. These counts identify stories already built, including held work; they are not approvals or upload counts.

030 initially appeared to have one story. Its status upload note explicitly says the completed upload is the standalone Apophis Short and is **not** an approval of an Apophis long. No long master was present in its studio-live final-export path. Excluded; exploratory stage claim released and its prior done/ref restored without a new approval. Earlier films are outside the channel's current stated finished-long Short supply.

## Recorded candidate and exact conflicts

Source: 031 locked VO `magnetic_field_flip_vo_v02a.wav`, recorded hash in status; its Scribe word record is hashed in SOURCE_AUDIT.json. The long's existing assembler maps opening row R44 to NASA Viking still `PIA00407.jpg`, then comparison graphics. Source master v02 is present in the NAS final-export folder.

Candidate: **Why Did Mars Lose Its Air?** VO 446.14–468.98 seconds, **22.84 seconds**, through the sentence ending “mass extinctions.” This is recorded speech, not a rewrite. SOURCE_AUDIT.json contains every recorded question plus the exact candidate transcript.

- The question ends at 447.58; “Because” starts at 448.36: **0.78 s** gap. Current bridge requirement is below 0.25 s. Removing it would make this a sentence edit rather than the requested continuous lift.
- “Because Mars is small” completes at 449.66: the answer is clear by **3.52 s** of the proposed cut. The current 70% payoff floor is **15.988 s**. A straight lift cannot satisfy that rule.
- The existing long's Mars opening is a still-derived plate. It cannot be called the native moving payoff opening required by the Short rules. No new footage or generation was authorized by this existing-long-picture-only brief.
- The existing solar-wind Short already uses the Earth flip/atmosphere comparison at 455.38–461.62. A Mars-led framing would need Chief's duplicate-idea check against that public story, before build.

Other recorded questions either depend on prior context, overlap the existing Test A/solar-wind stories, or do not offer a verified self-contained 22–27 s contiguous answer. No claim that all possible sentence-reordered edits are impossible: those are outside the continuous-lift interpretation examined here.

## Chief action needed

Please scope the next build: choose another tied least-served long (033 or 064) with a named qualifying interval, or explicitly authorize a sentence-edited 031 concept with a compliant existing moving opening and a ruling on its early answer/overlapping comparison. The worker has not waived these rules or generated new media. Preserve the no-spend and no-upload constraints.

No final Short, cover, contact sheet or gate result was manufactured: rendering a knowingly conflicting interval would not establish compliance. Steps 2–4 remain unfinished; progress stays 1/4. This is a scope hold, not a media-input hold.

## Session checks

- Audio/motion probe: the synthetic tool returned red 1 and blue 2 still frames; audio was explicitly omitted because this session does not support audio input. Neither audio_input nor moving_video_input was registered. No hearing or continuous-motion claim.
- Disk: about 11.7 GB free; prescribed `nas_offload.py --apply` reported another offload already running. No second offload started.
- No generation, credit spend, upload, schedule, privacy, listing or Buffer change. No NAS deletion. The long master and existing Shorts were not edited.
