# J6731 — OWB 029 Betelgeuse: time-running-out thumbnail option (film score fix)

**Worker draft (`gemini`) parked for Chief (`codex`). Nothing set in Studio; T010 untouched; £0 / 0 generation credits.**

- **Film:** OWB 029 (`029_Is-Betelgeuse-About-To-Explode`), YouTube ID `vP1BbqZ_dnM`
- **Live title:** `Betelgeuse Supernova: How Long Does It Have Left?`
- **Scheduled air:** Wed 30 Dec 2026 18:00 London (`2026-12-30T18:00:00Z`, Private scheduled)
- **Live Test & Compare (untouched):** `T010` (`experimentId: 1`, `CREATOR_EXPERIMENT_STATE_INITIALIZED`, 3-arm thumbnail-only: Arm 1 `BRIGHT AS MOON` / Arm 2 `PAST MARS` / Arm 3 `IT WAS DUST`, confirmed in J6352). A set Test & Compare is never replaced; nothing was opened or changed in Studio.
- **Film score issue (`05_Analytics/scorecard/film_scores.json`):** `thumbSameStory: false` — live primary `BRIGHT AS MOON` tells a brightness story while the live title asks *How Long Does It Have Left?*.

## Built option (`TIME RUNNING OUT`)

- **Builder:** `02_Video-Projects/029_Is-Betelgeuse-About-To-Explode/08_Thumbnail/build_betelgeuse_j6731_v01.py`
- **Metadata:** `02_Video-Projects/029_Is-Betelgeuse-About-To-Explode/08_Thumbnail/j6731_v01/COVER_LAYOUT.json`
- **1280×720 thumbnail (git-ignored JPG, mirrored to NAS + local checkout):**
  - NAS: `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/029_Is-Betelgeuse-About-To-Explode/08_Thumbnail/j6731_v01/029_betelgeuse_j6731_v01_TIME-RUNNING-OUT_vP1BbqZ_dnM.jpg`
  - Size: `1280×720`, `286,386` bytes (`280 KiB`, `< 2 MB`), SHA-256 `a3517f2998259142eb74f794a419029ff00814266ce653849bf7f9bca8a446aa`
- **168 px comparison sheet beside live A (`thumb_preview.py long --score`):**
  - NAS: `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/029_Is-Betelgeuse-About-To-Explode/08_Thumbnail/j6731_v01/029_betelgeuse_j6731_v01_vs_live_168px.jpg`
  - Size: `147,054` bytes, SHA-256 `bbcf935dfcc6efeed91bbf01d8a128e8c6e255e220444085776f4ed6caf947e9`
  - Row 1: live A `betelgeuse_thumb_A.jpg` (`BRIGHT AS MOON`)
  - Row 2: J6731 option `029_betelgeuse_j6731_v01_TIME-RUNNING-OUT_vP1BbqZ_dnM.jpg` (`TIME RUNNING OUT`)

## `thumb_preview.py --score` output

```text
PASS  betelgeuse_thumb_A.jpg  saturation=140.1  near_black=6%
PASS  029_betelgeuse_j6731_v01_TIME-RUNNING-OUT_vP1BbqZ_dnM.jpg  saturation=173.9  near_black=6%
```

## House-style & brief checks (`THUMBNAIL_AND_TITLE_RULES.md`)

| Check | Result | Detail |
|---|---|---|
| Dimensions & size | PASS | `1280×720` JPEG, `286,386` bytes (`< 2 MB`) |
| Same story as title | PASS | Hook `TIME RUNNING OUT` matches *Betelgeuse Supernova: How Long Does It Have Left?* without spoiling the ~100,000-year answer |
| No title repetition (§2.3) | PASS | Zero repeated words (`{TIME, RUNNING, OUT}` vs `{BETELGEUSE, SUPERNOVA, HOW, LONG, DOES, IT, HAVE, LEFT}`) |
| No fear framing (§1.9, §2.7) | PASS | Wonder/lifespan framing only; no doom, threat, or explosion-danger language; factually aligned with `betelgeuse_script_master_v02.md` (~10 Myr old, ~100 kyr remaining) |
| Typography & band (§2.5, §2.A.3, §2.B.2) | PASS | 3 words, house Arial Black capitals (`109 pt`, cap height `78 px` = `10.8%` of 720p), yellow hook word `TIME` (`#FFE600`), white `RUNNING OUT`, `7 px` black stroke + soft drop shadow, clean top band `y=16..110`, `37 px` gap above the star top limb (`y=147`), bottom-right duration badge completely clear |
| Subject & upscale (§2.1, §2.A.4) | PASS | Boiling crimson-red supergiant Betelgeuse (`594 px` disc + layered fiery corona filling the frame below the top band); verified harvest plate `07_Edit-Project/harvest_v01/mass_ejection.jpg` panel 3 (NASA, ESA, E. Wheatley (STScI), `opo22037a`), upscale `1.449×` (`≤ 2.35×` cap), no Orbit |
| Grade (§2.B.3, §2.A.1) | PASS | Mean HSV saturation `173.9` (target `120+`, floor `100`), near-black `6%` (`≤ 30%` cap) |
| Phone 168×94 read (§2.2, §2.B) | PASS | Visually verified on `029_betelgeuse_j6731_v01_vs_live_168px.jpg`: all three words (`TIME RUNNING OUT`) have crisp word separation (`34 px` gap) and the textured crimson star dominates the tile far more clearly than live A's split blur + Moon |
| Back-to-back contrast (§2.A.8) | PASS | Distinct colour family and subject texture vs preceding Sun 27 Dec OWB 033 Uranus (cool cyan/teal) |
| Scale ref note (§2.A.5) | Note for Chief | Per the J6731 brief (*"the red star filling most of the frame"*), no secondary Earth/Moon inset was added so the cover stays a single dying-star story rather than a size/brightness comparison (unlike live A `BRIGHT AS MOON` and B `PAST MARS`). Chief's call whether to approve as-is (like J2737/033 C) or request a small scale reference. |

## Next (parked for Chief)

1. Chief (`codex`) reviews the 1280×720 image and `029_betelgeuse_j6731_v01_vs_live_168px.jpg` on the NAS and decides PASS / rework / merge of this PR.
2. **Do not replace `T010`** while `T010` is armed on `vP1BbqZ_dnM` (airs Wed 30 Dec 2026 18:00 London; 14-day readback ~13 Jan 2027). If Chief passes this option, hold it for a follow-on test after `T010` finishes (or per Chief's ruling).
