# J4154 OWB 028 Gliese Series End Screen & Description Fixes Receipt (29 Nov 2026)

- **Job:** `J4154` (Acting Chief `codex` authorisation from `J4151` ruling in `jobs/reviews/J4151/REVIEW.md` and `jobs/reviews/J4151/IMMEDIATE.md`, under LEARNINGS rule 20)
- **Film / Video:** `OWB:028` — `F-jImX5h7ws` (*What Happens When a Star Enters Our Solar System?*)
- **Channel:** `UC_esArsDKd3GJvOkeO0DUog` (*Orbit With Ben*)
- **Worker:** `gemini` (Mac mini Studio specialist lane, CDP `9223` reusing existing `studio.youtube.com` tab under `07_Content-Ops/scripts/desk-lock.sh studio`, plus authenticated YouTube Data API v3)
- **Local raw receipts & paused stills (Mini, not committed):** `~/_desk/J4154/` (`before_api.json`, `before_studio.json`, `after_api.json`, `after_studio.json`, `verify_summary.json`, `doi_check.json`, `stills_before/*.png`, `before_layout_contact_sheet.png`, `stills_after/*.png`, `after_layout_contact_sheet.png`)
- **Spend / policy:** £0 spend, no upload, no public watch/Shorts page opened or played, no privacy/schedule change, no thumbnail or Test & Compare edit/reset, no Betelgeuse link added, no source-text rewrite, no new film-stage PASS granted.

## 1. Fresh Pre-Edit Baseline (`21:19:43Z` – `21:23:41Z`)

### Authenticated YouTube Data API v3 (`2026-11-29T21:19:43Z`)

- **Video:** `F-jImX5h7ws`
- **State:** `privacyStatus: public`, `uploadStatus: processed`, `publishAt: null`, `publishedAt: 2026-11-29T18:00:15Z`, `madeForKids: false`, `selfDeclaredMadeForKids: false`, `duration: PT8M18S`, `caption: true`, `categoryId: 28`, `tags: 8`
- **Title:** `What Happens When a Star Enters Our Solar System?`
- **Description:** `2064` chars (`sha256: 01d918cafd5278532b8e71d0435099e91009465827a6ebf82d89421cc374b2e9`); series playlist URL absent; `Sources:` present directly beneath `6:17 It Has Happened Before`.
- **Playlist membership:** Member of `PLOw2VKzGCOWU` (*What Would Happen If…: Black Holes, Neutron Stars and Extreme Space*, `public`, `13` items) at position `12` (`UExPdzJWS3pHQ09XVS45ODRDNTg0QjA4NkFBNkQy`, `public`).
- **Captions:** `en-GB` (`standard`, `serving`, `AUieDaaeP_7M7gfJCFNarypFdKTw_dpqdSYHrwWqOIjTQDH_`) and `en` (`asr`, `serving`, `AUieDaboEX4bFlHy-gP_YpakqXr3zOlY4pgvfDpULnxa8RiHLyQ`).
- **Top comment:** `UgwXqtegmP4hT7WtLuh4AaABAg` (`@OrbitWithBen`, pinned comment from `J0910`).

### Signed-In Studio CDP 9223 Baseline (`/edit` `21:23:30Z`, `/editor` `21:23:41Z`)

- **Video state:** `VIDEO_PRIVACY_PUBLIC`, `VIDEO_STATUS_PROCESSED`, title and `2064`-char description byte-identical to Data API v3.
- **Thumbnail Test & Compare (`videoCreatorExperiment`):**
  - `experimentId: 1`, `state: CREATOR_EXPERIMENT_STATE_STARTED`
  - `experimentStartTime: 1795975218 s, 53086121 ns`
  - `armCount: CREATOR_EXPERIMENT_ARM_COUNT_3` (`hasThumbnails: true`, `hasTitles: false`), 3 custom thumbnail arms (`custom_1`, `custom_2`, `custom_3`, version `v=6adcdeff`).
- **End screen (`startMs: 477833`, `477.833–497.833 s`):**
  - Element 1: `id: 1130171944979609251` — `Subscribe` (`isSubscribe: true`, `offsetMs: 0`, `durationMs: 20000`, `left: 0.822807`, `top: 0.5490654`, `width: 0.15438597`).
  - Element 2: `id: 1130171944979609064` — `Video: Best for viewer` (`VIDEO_TYPE_BEST_FOR_VIEWER`, `offsetMs: 0`, `durationMs: 20000`, `left: 0.022807017`, `top: 0.52492213`, `width: 0.322807`).

## 2. Paused Studio Preview Layout Inspection (`477.833–497.833 s`)

Before editing, 10 paused Studio End Screen preview stills (`paused=True`, `readyState=4`) were captured across the entire 20-second end-screen window, covering the closing-card boundary and all three `cuts_v03.json` end-screen shots (`~/_desk/J4154/stills_before/` and `before_layout_contact_sheet.png`):

| Cut (`cuts_v03.json`) | Interval | Sampled paused timestamps | Visual check against proposed playlist box (`left 0.0228`, `top 0.1308`, `width 0.3228`) |
|---|---|---|---|
| `r39_closing_card` boundary (`eso_lasilla_ntt.mp4`) | `472.84–477.84 s` | `477.833 s` | Closing-card text already faded out before `477.833 s`; proposed upper-left box sits over empty night sky; bottom-left credit `ESO/B. Tafreshi (twanight.org) · CC BY 4.0` completely clear. |
| `r40_end_screen_a` (`eso_mw_lasilla.mp4`, `overlays: []`) | `477.84–484.50 s` | `478.300 s`, `481.000 s`, `484.200 s` | Proposed upper-left box sits over open starfield sky, clear of the Milky Way core, observatory dome silhouette (lower-left), bottom-left credit `ESO/S. Brunier · CC BY 4.0`, and Subscribe (lower-right). |
| `r40_end_screen_b` (`comet_a3.jpg`, `overlays: []`) | `484.50–491.17 s` | `485.000 s`, `488.000 s`, `490.800 s` | Proposed upper-left box sits above the Comet A3 streak (leaving the comet visible below the card, improving on the previous lower-left placement), clear of bottom-left credit `NASA/Matthew Dominick` and Subscribe. |
| `r40_end_screen_c` (`eso_startrails.mp4`, `overlays: []`) | `491.17–497.84 s` | `491.600 s`, `494.500 s`, `497.200 s` | Proposed upper-left box sits over open twilight sky/star trails, clear of the observatory ridge (lower-centre/right), bottom-left credit `R. Wesson/ESO · CC BY 4.0`, and Subscribe. |

- **Clearance vs Subscribe:** Playlist occupies `x ∈ [0.0228, 0.3456]`, `y ∈ [0.1308, 0.4536]`; Subscribe occupies `x ∈ [0.8228, 0.9772]`, `y ∈ [0.5491, 0.8235]` (horizontal separation `0.477`, vertical separation `0.095`).
- **Layout determination:** Proposed upper-left playlist coordinates (`left 0.022807017`, `top 0.13084112`, `width 0.322807`) are safe across all three shots and transitions.

## 3. Changes Applied (`F-jImX5h7ws` Only)

1. **Description (`21:27Z`, 0 dialogs):** Inserted once on its own line directly above `Sources:` (matching Titan `T3cBBss1F60` and Earth Spin `6bbbvfCx6zY` paragraph spacing):
   ```text
   More from the What Would Happen If… series: https://www.youtube.com/playlist?list=PLOw2VKzGCOWU
   ```
   Description length changed `2064 -> 2161` chars (`sha256: bc48a380efc98452f4577af700de066f608ee768cb8023d1a82129884893f549`). No test-reset prompt appeared.
2. **End screen (`21:32Z`):** Removed only `Video: Best for viewer` (`1130171944979609064`), preserved `Subscribe: Orbit With Ben` (`1130171944979609251`), and added playlist `PLOw2VKzGCOWU` (*What Would Happen If…: Black Holes, Neutron Stars and Extreme Space*) at the verified upper-left snap slot (`7:57:25 – 8:17:25`).

## 4. Reload & Read-Back Verification (`21:32:58Z` – `21:33:19Z`)

### Authenticated YouTube Data API v3 (`2026-11-29T21:32:58Z`)

- **Description:** `2161` chars (`sha256: bc48a380efc98452f4577af700de066f608ee768cb8023d1a82129884893f549`), exact byte-for-byte match to expected output; series line count = `1`, directly above `Sources:`; no Betelgeuse link; chapters, sources, image credits and footer byte-identical.
- **Protected fields unchanged:** `title`, `status` (`public`, `processed`, `publishAt: null`, `madeForKids: false`), `tags`, `categoryId`, `duration`, `captions` (2 tracks), top/pinned comment (`UgwXqtegmP4hT7WtLuh4AaABAg`), playlist membership (`PLOw2VKzGCOWU` pos `12`, `13` items), and sibling longs (`T3cBBss1F60`, `6bbbvfCx6zY`) all byte-identical.

### Fresh Studio CDP 9223 Reload (`/editor` `21:33:09Z`, `/edit` `21:33:19Z`)

- **End screen (`startMs: 477833`):** Exactly 2 elements:
  1. `id: 1130171944979609251` — `Subscribe` (`isSubscribe: true`, `offsetMs: 0`, `durationMs: 20000`, `left: 0.822807`, `top: 0.5490654`, `width: 0.15438597`) — **unchanged**.
  2. `id: 347085738532705306` — `Playlist` (`playlistId: PLOw2VKzGCOWU`, `offsetMs: 0`, `durationMs: 20000`, `left: 0.022807017`, `top: 0.13084112`, `width: 0.322807`) — **exact target**.
- **Running Test & Compare (`videoCreatorExperiment`):** Unchanged to the nanosecond (`experimentId: 1`, `CREATOR_EXPERIMENT_STATE_STARTED`, `experimentStartTime: 1795975218 s / 53086121 ns`, `CREATOR_EXPERIMENT_ARM_COUNT_3`, `hasThumbnails: true`, `hasTitles: false`, all 3 custom thumbnail arms `v=6adcdeff` intact).
- **Post-save paused layout stills:** 8 paused stills captured across `477.833–497.200 s` (`~/_desk/J4154/stills_after/` and `after_layout_contact_sheet.png`) and visually inspected; playlist card and Subscribe button render cleanly clear of all subjects, comet streak, bottom-left credits, and each other.

## 5. Read-Only Ordinary-Browser DOI Destination Check (`21:34:17Z` – `21:34:20Z`)

Checked read-only in a clean Chrome browser window (`channel="chrome"`, no playback, no challenge/CAPTCHA bypass attempted, no source text edited):

| DOI | Resolved URL | HTTP | Result |
|---|---|---|---|
| `10.1051/0004-6361/201629835` | `https://www.aanda.org/articles/aa/full_html/2016/11/aa29835-16/aa29835-16.html` | `403` | **Still inaccessible** at publisher destination (`title: "aanda.org"`, empty body/metadata). No bypass attempted; source text unchanged. |
| `10.1126/science.1187535` | `https://www.science.org/doi/10.1126/science.1187535` | `200` | **Reachable metadata confirmed:** *Capture of the Sun's Oort Cloud from Stars in Its Birth Cluster* — Harold F. Levison, Martin J. Duncan, Ramon Brasser, David E. Kaufmann (*Science*, AAAS, `2010-07-09`). Matches the live description citation. |

## 6. Description Before & After (`F-jImX5h7ws`)

### Before (`2064` chars, rollback text)

```text
What happens when a star enters our solar system? Gliese 710 is an orange dwarf star heading straight towards the outer edge of our Solar System.

Follow the Gaia measurements, the scale of the flyby and the changing night sky, from a star we cannot see unaided today to a future bright orange visitor.

Chapters
0:00 A star on the move
0:42 The Star Heading Our Way
2:06 How Close Will It Come?
3:29 Into the Oort Cloud
4:41 The Comet Shower
5:35 A New Brightest Star
6:17 It Has Happened Before

Sources: Bailer-Jones (2022), The Astrophysical Journal Letters 935 L9 — Gaia DR3 encounter distance and timing (https://doi.org/10.3847/2041-8213/ac816a); Berski & Dybczyński (2016), Astronomy & Astrophysics 595 L10 — peak brightness and the predicted comet shower (https://doi.org/10.1051/0004-6361/201629835); NASA Science, Oort Cloud Facts — the distant comet reservoir (https://science.nasa.gov/solar-system/oort-cloud/facts/); Mamajek et al. (2015), The Astrophysical Journal Letters 800 L17 — the past flyby of Scholz’s star (https://doi.org/10.1088/2041-8205/800/1/L17); Levison et al. (2010), Science 329, 187–190 — capture of comets in the Sun’s birth cluster (https://doi.org/10.1126/science.1187535).

Image credits: ESA/Gaia/DPAC (CC BY-SA 3.0 IGO); ESA/ATG medialab, background ESO/S. Brunier (CC BY 4.0); ESA/Hubble & NASA (CC BY 4.0); NASA, ESA and Hubble; ESO; ESO/B. Tafreshi (twanight.org); ESO/S. Brunier; R. Wesson/ESO (ESO material CC BY 4.0); NASA/JPL-Caltech; NASA/JPL-Caltech/UCLA; NASA/JPL-Caltech/SwRI/MSSS (colour-enhanced); NASA/JPL/Space Science Institute; NASA/JPL (green and orange filters); NASA/Bill Ingalls; NASA/Matthew Dominick; NASA/JSC; NASA/LRO; NASA/SDO. Agency imagery is cropped, graded and edited; artist’s concepts are identified on screen. Licences: https://creativecommons.org/licenses/by/4.0/ and https://creativecommons.org/licenses/by-sa/3.0/igo/ .

Pictures: AI-generated scenes and original animated explainers alongside NASA/ESA/ESO imagery. Facts: the film’s numbers are checked against the sources listed above.
```

### After (`2161` chars, verified live)

```text
What happens when a star enters our solar system? Gliese 710 is an orange dwarf star heading straight towards the outer edge of our Solar System.

Follow the Gaia measurements, the scale of the flyby and the changing night sky, from a star we cannot see unaided today to a future bright orange visitor.

Chapters
0:00 A star on the move
0:42 The Star Heading Our Way
2:06 How Close Will It Come?
3:29 Into the Oort Cloud
4:41 The Comet Shower
5:35 A New Brightest Star
6:17 It Has Happened Before

More from the What Would Happen If… series: https://www.youtube.com/playlist?list=PLOw2VKzGCOWU

Sources: Bailer-Jones (2022), The Astrophysical Journal Letters 935 L9 — Gaia DR3 encounter distance and timing (https://doi.org/10.3847/2041-8213/ac816a); Berski & Dybczyński (2016), Astronomy & Astrophysics 595 L10 — peak brightness and the predicted comet shower (https://doi.org/10.1051/0004-6361/201629835); NASA Science, Oort Cloud Facts — the distant comet reservoir (https://science.nasa.gov/solar-system/oort-cloud/facts/); Mamajek et al. (2015), The Astrophysical Journal Letters 800 L17 — the past flyby of Scholz’s star (https://doi.org/10.1088/2041-8205/800/1/L17); Levison et al. (2010), Science 329, 187–190 — capture of comets in the Sun’s birth cluster (https://doi.org/10.1126/science.1187535).

Image credits: ESA/Gaia/DPAC (CC BY-SA 3.0 IGO); ESA/ATG medialab, background ESO/S. Brunier (CC BY 4.0); ESA/Hubble & NASA (CC BY 4.0); NASA, ESA and Hubble; ESO; ESO/B. Tafreshi (twanight.org); ESO/S. Brunier; R. Wesson/ESO (ESO material CC BY 4.0); NASA/JPL-Caltech; NASA/JPL-Caltech/UCLA; NASA/JPL-Caltech/SwRI/MSSS (colour-enhanced); NASA/JPL/Space Science Institute; NASA/JPL (green and orange filters); NASA/Bill Ingalls; NASA/Matthew Dominick; NASA/JSC; NASA/LRO; NASA/SDO. Agency imagery is cropped, graded and edited; artist’s concepts are identified on screen. Licences: https://creativecommons.org/licenses/by/4.0/ and https://creativecommons.org/licenses/by-sa/3.0/igo/ .

Pictures: AI-generated scenes and original animated explainers alongside NASA/ESA/ESO imagery. Facts: the film’s numbers are checked against the sources listed above.
```
