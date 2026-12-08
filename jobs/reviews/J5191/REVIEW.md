# J5191: sleep film packaging review (13q4_EoLEN4, airs Sat 12 Dec 2026)

Reviewer: Claude Code (claudecode, worker fallback for J5191). Read-only, £0. No live edit, no test armed, public video not played.
Read at 2026-12-08 ~09:50 UTC.

## Verdict: KEEP

The live listing is the approved listing, field for field. Nothing changed by hand since the J2861 upload read-back (AGENTS.md lesson 8: no difference to record). Thumbnail and title pass the rules below. No change is proposed, so no Chief job is needed.

## Fresh live read

Source: YouTube Data API `videos.list` (snippet, status, contentDetails) and the Orbit Studio edit page on CDP 9223 (existing Studio tab reused; channel `UC_esArsDKd3GJvOkeO0DUog` checked).

| Field | Live (8 Dec) | Approved (J2861 read-back, 15 Nov) | Same? |
|---|---|---|---|
| Title | Space Documentary for Sleep: A Slow Journey From the Moon to Andromeda (70 chars) | same | yes |
| Description first line | "A slow space documentary for sleep: 108 minutes drifting from the Moon, out through the planets and the nearby stars, to the Andromeda galaxy. Quiet narration over one soft bed of music, a picture that dims after twenty minutes, and no sudden sounds." | full description is byte-identical to `11_Upload-Package/Descriptions/sleep_video_01_description_v01.txt` | yes |
| Chapters | 13, 0:00 I · The Drifting Moon … 1:37:58 XIII · When Two Galaxies Meet | same 13 lines | yes |
| Tags | 18 (Andromeda galaxy … the Moon) | same 18, same order | yes |
| Privacy | private | private | yes |
| publishAt | 2026-12-12T21:00:00Z (Sat 12 Dec, 21:00 London) | same | yes |
| Studio visibility | "Scheduled" | "Schedule as public: 12 Dec 2026, 21:00" | yes |
| Made for kids | false | false | yes |
| Category / duration | 28 / PT1H48M23S | same | yes |
| Thumbnail | FALL ASLEEP IN SPACE over backlit Cassini Saturn (copy: `live_thumb_2026-12-08.jpg`) | `08_Thumbnail/sleep_video_01_thumb_option_A_v01.jpg` (sha256 f7e41f1d…) | yes, same picture (YouTube's recompressed copy, so the hash differs; side-by-side at 168 px and full size match) |
| Test & Compare | none: the edit page shows one title, one thumbnail and the plain "A/B testing" button, no running test | none | yes |

## Thumbnail score (168 px)

`thumb_preview.py long live_thumb.jpg approved_thumb.jpg --score --house owb`: **PASS** both, saturation 168.3 / 168.6 (rule ≥100, target 120), near-black 3% (rule ≤30%).

Against studio/RULES.md Packaging and THUMBNAIL_AND_TITLE_RULES.md:
- HOOK names the subject: PASS. FALL ASLEEP IN SPACE says what the film is for and where it goes; no vague question.
- Band: PASS. Text sits in a band across the top, clear of Saturn; yellow hook word, white rest, house font and outline.
- Grade: PASS (168).
- Phone: PASS. At 168 px both lines read and Saturn's rings are the single clear shape.
- Note only: the hook is four words against the "2–3 words" guide. "IN SPACE" is the subject, it reads at 168 px, and this cover was approved on the SLEEP01 board card (J2452). Not worth a change four days before air.

## Title (LEARNINGS rule 26, search first)

PASS. It opens with the phrase people type, "Space Documentary for Sleep" (also the exact tag and the description's first words), and the journey follows as the second part. 70 characters, at the rule's limit.

## Evidence

- `jobs/reviews/J5191/live_thumb_2026-12-08.jpg`: live thumbnail as served by YouTube (maxres, 1280×720).
- Raw API response, Studio page text and screenshot: `~/_desk/J5191/` on the Mini (`api.json`, `studio.json`, `studio_edit.png`, `preview.jpg`).
