# J4000 Titan → Uranus Next-Film Link & End-Screen Execution Receipt (27 Dec 2026)

- **Job:** `J4000` (Acting Chief `codex` ruling on `J3998`; Uranus replacement ID updated to `6mxqkWoUiPk` by Chief `claude` on 25 Dec 2026 `14:55Z`; reopened for Titan/Uranus half by Chief `claude` on 27 Dec 2026 `19:44Z`)
- **Related jobs:** `J3998` (audit), `J3999` (done), `J4070` (done), `J4139` (done; Gliese phase completed & verified in PR #1467 on 29 Nov 2026), `J2986` (original OWB 033 upload `oASsmqZfWU4`, replaced & untouched), `J6920` (v07b replacement upload `6mxqkWoUiPk`), `J7246` / `J7247` (27 Dec public verifications)
- **Films:** `OWB:027` (`6bbbvfCx6zY`, Gliese phase verified in PR #1467 and re-confirmed untouched today), `OWB:028` (`F-jImX5h7ws`, untouched), `OWB:032` (`T3cBBss1F60`, edited), `OWB:033` (`6mxqkWoUiPk`, verified Public; old upload `oASsmqZfWU4` verified still Private)
- **Worker:** `gemini` (Mac mini, signed-in Orbit Studio CDP `9223` via `cdp_tabs.reuse_page` + authenticated YouTube Data API v3 on `UC_esArsDKd3GJvOkeO0DUog`)
- **Raw local receipts (Mini):** `~/_desk/J4000/titan_before_api.json`, `titan_before_api_fresh.json`, `titan_before_studio.json`, `titan_endscreen_preview_572.png`, `titan_endscreen_preview_581.png`, `titan_endscreen_save_receipt.json`, `titan_after_studio.json`, `titan_after_api.json`, `titan_edit_reloaded_after_save.png`, `titan_editor_final_reloaded.png`
- **Spend / policy:** £0 spend, no public watch page / playback, no publication-state change, no upload, no Test & Compare edit or replacement, `J2986` untouched.

## 1. Fresh Pre-Edit Verification (`20:39:22Z` – `20:48:08Z`)

### Authenticated YouTube Data API v3 (`2026-12-27T20:39:22.283Z`, channel `UC_esArsDKd3GJvOkeO0DUog` *Orbit With Ben*)

| Video | Film | Privacy | `publishAt` | `publishedAt` | Upload | Exact Live Title | Desc Len |
|---|---|---|---|---|---|---|---|
| `6mxqkWoUiPk` | OWB 033 (Uranus v07b, `J6920`) | `public` | `null` | `2026-12-27T18:00:04Z` | `processed` | `Uranus Facts: What Knocked This Planet Onto Its Side?` | `4735` |
| `oASsmqZfWU4` | OWB 033 (replaced v05, `J2986`) | `private` | `null` | `2026-11-18T06:09:40Z` | `processed` | `Uranus Facts: What Knocked This Planet Onto Its Side?` | `4801` |
| `T3cBBss1F60` | OWB 032 (Titan) | `public` | `null` | `2026-11-25T18:00:24Z` | `processed` | `What Would Happen If You Landed on Titan? (Seas of Liquid Gas)` | `2911` |
| `6bbbvfCx6zY` | OWB 027 (Earth Spin) | `public` | `null` | `2026-11-22T18:00:06Z` | `processed` | `What If Earth Stopped Spinning? (It's Already Slowing Down)` | `2046` |
| `F-jImX5h7ws` | OWB 028 (Gliese) | `public` | `null` | `2026-11-29T18:00:15Z` | `processed` | `What Happens When a Star Enters Our Solar System?` | `2161` |

- `02_Video-Projects/033_Why-This-Planet-Has-21-Year-Winters/status.json` confirms `6mxqkWoUiPk` is the active OWB 033 Uranus long (`v07b`, `J6920`, replacing `oASsmqZfWU4` which stays Private with no `publishAt`).
- Canonical playlist `PLOw2VKzGCOWU` (*What Would Happen If…: Black Holes, Neutron Stars and Extreme Space*): `14` items; `T3cBBss1F60` at pos `10` (`UExPdzJWS3pHQ09XVS40NzZCMERDMjVEN0RFRThB`), `6bbbvfCx6zY` at pos `11` (`UExPdzJWS3pHQ09XVS5EMEEwRUY5M0RDRTU3NDJC`), `F-jImX5h7ws` at pos `12` (`UExPdzJWS3pHQ09XVS45ODRDNTg0QjA4NkFBNkQy`).
- Pre-edit `T3cBBss1F60` description in Studio reload (`20:48:08Z`) matched Data API (`20:39:22Z`) byte-for-byte (`2911` chars, no Ben hand-edits to reconcile); carried `More from the What Would Happen If… series: https://www.youtube.com/playlist?list=PLOw2VKzGCOWU` once above `Sources:`, and did NOT contain `6mxqkWoUiPk`.

### Signed-In Studio CDP 9223 Before-State (`T3cBBss1F60`)

- `/editor` end screen read at `2026-12-27T20:46:55Z` (`startMs: 565433`, `565.433–585.433 s`, Studio `9:25:13–9:45:13`):
  - Element 1: `id: 6920641910570199952` (`channelEndscreenElement.isSubscribe: true`, `offsetMs: 0`, `durationMs: 20000`, `left: 0.822807`, `width: 0.15438597`, `top: 0.5490654`)
  - Element 2: `id: 7236763984296743239` (`playlistEndscreenElement.playlistId: PLOw2VKzGCOWU`, `offsetMs: 0`, `durationMs: 20000`, `left: 0.022807017`, `width: 0.322807`, `top: 0.13084112`)
- `/edit` Test & Compare (`T032`, `videoCreatorExperiment`) read at `2026-12-27T20:48:08Z`:
  - `state: CREATOR_EXPERIMENT_STATE_FINISHED`, `selectedArm: CREATOR_EXPERIMENT_ARM_1`
  - `experimentStartTime: { seconds: "1795629626", nanos: 551531079 }`
  - `experimentFinishTime: { seconds: "1796841345", nanos: 757206165 }`

## 2. Changes Applied (`T3cBBss1F60` Only)

1. **End Screen (`/video/T3cBBss1F60/editor`, saved `2026-12-27T20:47:14Z`, 0 dialogs):**
   - Added 3rd element: **Video → Choose specific video**, searched exact video ID `6mxqkWoUiPk` (1 match: *Uranus Facts: What Knocked This Planet Onto Its Side?*; confirmed not `oASsmqZfWU4`).
   - Placed non-overlapping at top-right (`left: 0.654386`, `width: 0.322807`, `top: 0.13084112`), `offsetMs: 0`, `durationMs: 20000` (`565.433–585.433 s`, Studio `9:25:13–9:45:13`).
   - Preserved both existing approved elements unchanged: Subscribe (`6920641910570199952`, bottom-right) and series playlist `PLOw2VKzGCOWU` (`7236763984296743239`, top-left).
   - Visual outro check at `572 s` (JWST NIRCam Uranus + `INFRARED VIEW` label) and `581 s` (Voyager 2 Uranus) confirmed the central planet subject and `INFRARED VIEW` label sit completely clear between the top-left Playlist and top-right Video elements with zero overlap and zero obstructed essential content.
2. **Description (`/video/T3cBBss1F60/edit`, saved `2026-12-27T20:48:16Z`, 0 dialogs):**
   - Added one line once directly below the series playlist line and above `Sources:`, preserving every other description byte (`2911 -> 3030` chars):

```text
Next in the series, Uranus Facts: What Knocked This Planet Onto Its Side?: https://www.youtube.com/watch?v=6mxqkWoUiPk
```

## 3. Post-Save Reload & Read-Back Verification

- **Studio CDP 9223 fresh hard-reload read-back (`/edit` at `2026-12-27T20:48:21Z`, `/editor` at `2026-12-27T20:48:26Z`):**
  - Description: `3030` chars, byte-identical to expected description and Data API; Save button disabled/committed, `0` dialogs.
  - End screen (`T3cBBss1F60`, `startMs: 565433`, `565.433–585.433 s`, `3` elements):
    1. `id: 6920641910570199952` — Subscribe (`isSubscribe: true`, `left: 0.822807`, `width: 0.15438597`, `top: 0.5490654`, `offsetMs: 0`, `durationMs: 20000`) — **unchanged**
    2. `id: 7236763984296743239` — Playlist `PLOw2VKzGCOWU` (`left: 0.022807017`, `width: 0.322807`, `top: 0.13084112`, `offsetMs: 0`, `durationMs: 20000`) — **unchanged**
    3. `id: 4009248885882750993` — Video `6mxqkWoUiPk` (`VIDEO_TYPE_FIXED`, `playbackStartMs: 0`, `left: 0.654386`, `width: 0.322807`, `top: 0.13084112`, `offsetMs: 0`, `durationMs: 20000`) — **new, non-overlapping**
  - Test & Compare (`T032`): **unchanged to the nanosecond** (`CREATOR_EXPERIMENT_STATE_FINISHED`, `CREATOR_EXPERIMENT_ARM_1`, start `1795629626.551531079`, finish `1796841345.757206165`).
- **Authenticated YouTube Data API v3 read-back (`2026-12-27T20:48:47.671Z`):**
  - `T3cBBss1F60`: description `3030` chars (exact byte-for-byte match; inserted line count = `1`, positioned directly below `PLOw2VKzGCOWU` and above `Sources:`). `title`, `tags`, `categoryId`, `defaultLanguage`, `defaultAudioLanguage`, and `status` (`privacyStatus: public`, `publishAt: null`, `madeForKids: false`) **all byte-identical** to before-state.
  - `6mxqkWoUiPk`: still `public`, `title`/`tags`/`categoryId`/`status`/`description` (`4735` chars) **all byte-identical** to before-state.
  - `6bbbvfCx6zY` (Earth Spin, Gliese link from PR #1467), `F-jImX5h7ws` (Gliese), and `oASsmqZfWU4` (old Private Uranus upload): **all byte-identical** to before-state.

## 4. Job Completion Status

Both public-conditioned phases of `J4000` are now complete and reload-verified:
1. **Earth Spin (`6bbbvfCx6zY`) → Gliese (`F-jImX5h7ws`):** completed & reload-verified 29 Nov 2026 (PR #1467), re-confirmed intact 27 Dec 2026 (`20:48:47Z`).
2. **Titan (`T3cBBss1F60`) → Uranus (`6mxqkWoUiPk`):** completed & reload-verified 27 Dec 2026 (`20:48:21Z–20:48:47Z`, this receipt).

## 5. Rollback Text (`T3cBBss1F60` Pre-Edit Description, `2911` chars)

```text
What would happen if you landed on Titan? Saturn's largest moon has an orange nitrogen sky that presses 1.5 times harder than the air in your room.

Descend with Huygens past branching river channels to a plain scattered with rounded pebbles. Explore a world where water ice plays the role of rock and methane rain falls slowly through dense air.

From the seas of Kraken Mare to the chemistry of a spark on the shore, follow the clues that make Titan such a different place to land — and such an inviting world to explore by flying.

Chapters
0:00 Beneath the Orange Sky
0:50 The Moon With a Sky
2:17 Where Water Is Rock
4:05 Rain in Slow Motion
5:24 The Seas of Kraken Mare
6:29 Why a Match Won't Burn
7:54 The World Where You Could Fly

More from the What Would Happen If… series: https://www.youtube.com/playlist?list=PLOw2VKzGCOWU

Sources: Fulchignoni et al. (2005), Nature — Huygens surface pressure and temperature measurements (https://www.nature.com/articles/nature04314); Lebreton et al. (2005), Nature — Huygens descent and landing (https://www.nature.com/articles/nature04347); NASA Science, Titan Facts — water-ice terrain, methane weather and atmosphere (https://science.nasa.gov/saturn/moons/titan/facts/); Lorenz (1993), Planetary and Space Science — predicted methane raindrop sizes and fall speeds (https://www.sciencedirect.com/science/article/abs/pii/0032063393900487); NASA/Johns Hopkins APL, Dragonfly: Why Titan? — dense air, low gravity and rainfall (https://dragonfly.jhuapl.edu/Why-Titan/).

Image credits: NASA/JPL-Caltech/Space Science Institute (Cassini ISS: PIA08167, PIA08733, PIA12621, PIA14584, PIA14602, PIA14909, PIA14922, PIA17163, PIA17172, PIA17177, PIA20016, PIA21445, PIA21450, PIA21610, PIA21890, PIA21902, PIA22766); ESA/NASA/JPL/University of Arizona (Huygens DISR: PIA07231, PIA07232, PIA07236); NASA/JPL-Caltech/ASI/Cornell (Cassini Radar: PIA09182, PIA17031, PIA20021); NASA/JPL-Caltech/University of Arizona/University of Idaho/DLR (Cassini VIMS: PIA12481, PIA21434); NASA/JPL/KSC (PIA01050 Cassini-Huygens launch, PIA02238 Voyager 1 Titan, PIA18182 Voyager 2 Uranus); NASA/Johns Hopkins APL/Goddard Space Flight Center/Steve Gribben (Dragonfly mission concept and SVS 20311 animations); NASA Johnson Space Center (Apollo 17 AS17-148-22727); NASA/Stennis Space Center/Danny Nowlin (SSC20210116_GR8438 RS-25 hot-fire test); NASA, ESA, CSA, STScI, J. DePasquale (STScI) (JWST NIRCam Uranus weic2310a, CC BY 4.0, https://creativecommons.org/licenses/by/4.0/); Caspar Netscher (1671) / Haags Historisch Museum / Wikimedia Commons (Portrait of Christiaan Huygens, public domain). Agency and Commons imagery is cropped, colour-graded and animated with slow camera moves.

Pictures: Original animated explainers alongside NASA/ESA/CSA/ASI/APL/Wikimedia Commons imagery, with AI-assisted voice and editing. Facts: every number is checked against the sources listed above.
```

## 6. Post-Edit Description (`T3cBBss1F60`, `3030` chars)

```text
What would happen if you landed on Titan? Saturn's largest moon has an orange nitrogen sky that presses 1.5 times harder than the air in your room.

Descend with Huygens past branching river channels to a plain scattered with rounded pebbles. Explore a world where water ice plays the role of rock and methane rain falls slowly through dense air.

From the seas of Kraken Mare to the chemistry of a spark on the shore, follow the clues that make Titan such a different place to land — and such an inviting world to explore by flying.

Chapters
0:00 Beneath the Orange Sky
0:50 The Moon With a Sky
2:17 Where Water Is Rock
4:05 Rain in Slow Motion
5:24 The Seas of Kraken Mare
6:29 Why a Match Won't Burn
7:54 The World Where You Could Fly

More from the What Would Happen If… series: https://www.youtube.com/playlist?list=PLOw2VKzGCOWU
Next in the series, Uranus Facts: What Knocked This Planet Onto Its Side?: https://www.youtube.com/watch?v=6mxqkWoUiPk

Sources: Fulchignoni et al. (2005), Nature — Huygens surface pressure and temperature measurements (https://www.nature.com/articles/nature04314); Lebreton et al. (2005), Nature — Huygens descent and landing (https://www.nature.com/articles/nature04347); NASA Science, Titan Facts — water-ice terrain, methane weather and atmosphere (https://science.nasa.gov/saturn/moons/titan/facts/); Lorenz (1993), Planetary and Space Science — predicted methane raindrop sizes and fall speeds (https://www.sciencedirect.com/science/article/abs/pii/0032063393900487); NASA/Johns Hopkins APL, Dragonfly: Why Titan? — dense air, low gravity and rainfall (https://dragonfly.jhuapl.edu/Why-Titan/).

Image credits: NASA/JPL-Caltech/Space Science Institute (Cassini ISS: PIA08167, PIA08733, PIA12621, PIA14584, PIA14602, PIA14909, PIA14922, PIA17163, PIA17172, PIA17177, PIA20016, PIA21445, PIA21450, PIA21610, PIA21890, PIA21902, PIA22766); ESA/NASA/JPL/University of Arizona (Huygens DISR: PIA07231, PIA07232, PIA07236); NASA/JPL-Caltech/ASI/Cornell (Cassini Radar: PIA09182, PIA17031, PIA20021); NASA/JPL-Caltech/University of Arizona/University of Idaho/DLR (Cassini VIMS: PIA12481, PIA21434); NASA/JPL/KSC (PIA01050 Cassini-Huygens launch, PIA02238 Voyager 1 Titan, PIA18182 Voyager 2 Uranus); NASA/Johns Hopkins APL/Goddard Space Flight Center/Steve Gribben (Dragonfly mission concept and SVS 20311 animations); NASA Johnson Space Center (Apollo 17 AS17-148-22727); NASA/Stennis Space Center/Danny Nowlin (SSC20210116_GR8438 RS-25 hot-fire test); NASA, ESA, CSA, STScI, J. DePasquale (STScI) (JWST NIRCam Uranus weic2310a, CC BY 4.0, https://creativecommons.org/licenses/by/4.0/); Caspar Netscher (1671) / Haags Historisch Museum / Wikimedia Commons (Portrait of Christiaan Huygens, public domain). Agency and Commons imagery is cropped, colour-graded and animated with slow camera moves.

Pictures: Original animated explainers alongside NASA/ESA/CSA/ASI/APL/Wikimedia Commons imagery, with AI-assisted voice and editing. Facts: every number is checked against the sources listed above.
```
