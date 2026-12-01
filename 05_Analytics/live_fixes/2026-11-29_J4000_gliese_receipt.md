# J4000 Gliese Next-Film Link Execution Receipt (29 Nov 2026)

- **Job:** `J4000` (Acting Chief `codex` ruling on `J3998`, reopened by `codex` via `J4139` on 29 Nov 2026 at `18:52Z`)
- **Related jobs:** `J3998` (audit), `J3999` (done; PR #1430 open), `J4069` / `J4108` (29 Nov audits), `J4070` (done; added `F-jImX5h7ws` to `PLOw2VKzGCOWU`), `J4139` (done; Chief Gliese gate acceptance), `J2986` (OWB 033 Uranus upload & post-public hold, untouched)
- **Films:** `OWB:027` (`6bbbvfCx6zY`), `OWB:028` (`F-jImX5h7ws`), `OWB:032` (`T3cBBss1F60`, untouched), `OWB:033` (`oASsmqZfWU4`, untouched)
- **Worker:** `gemini` (Mac mini, signed-in Orbit Studio CDP `9223` reusing existing `studio.youtube.com` tab `F9A00B70676F11B46A78B3EC5CC2BF34` + authenticated YouTube Data API v3 on `UC_esArsDKd3GJvOkeO0DUog`)
- **Raw local receipts (Mini):** `~/_desk/J4000/before_api.json`, `before_studio.json`, `after_api.json`, `after_studio.json`
- **Spend / policy:** £0 spend, no public watch page / playback, no publication-state change, no upload, no Test & Compare edit or replacement.

## 1. Fresh Pre-Edit Verification (`18:55:29Z` – `18:59:57Z`)

### Authenticated YouTube Data API v3 (`2026-11-29T18:55:29Z`, channel `UC_esArsDKd3GJvOkeO0DUog` *Orbit With Ben*)

| Video | Film | Privacy | `publishAt` | `publishedAt` | Upload | Exact Live Title | Playlist `PLOw2VKzGCOWU` |
|---|---|---|---|---|---|---|---|
| `F-jImX5h7ws` | OWB 028 (Gliese) | `public` | `null` | `2026-11-29T18:00:15Z` | `processed` | `What Happens When a Star Enters Our Solar System?` | Member pos `12` (`UExPdzJWS3pHQ09XVS45ODRDNTg0QjA4NkFBNkQy`) |
| `6bbbvfCx6zY` | OWB 027 (Earth Spin) | `public` | `null` | `2026-11-22T18:00:06Z` | `processed` | `What If Earth Stopped Spinning? (It's Already Slowing Down)` | Member pos `11` (`UExPdzJWS3pHQ09XVS5EMEEwRUY5M0RDRTU3NDJC`) |
| `T3cBBss1F60` | OWB 032 (Titan) | `public` | `null` | `2026-11-25T18:00:24Z` | `processed` | `What Would Happen If You Landed on Titan? (Seas of Liquid Gas)` | Member pos `10` (`UExPdzJWS3pHQ09XVS40NzZCMERDMjVEN0RFRThB`) |
| `oASsmqZfWU4` | OWB 033 (Uranus) | `private` | `2026-12-09T18:00:00Z` | `2026-11-18T06:09:40Z` | `processed` | `Why Knocked-Sideways Uranus Has 21-Year Winters` | Not in `PLOw2VKzGCOWU` (in *Real Worlds* per `J2986`) |

- Canonical playlist `PLOw2VKzGCOWU` (*What Would Happen If…: Black Holes, Neutron Stars and Extreme Space*): `public`, `13` items (`reportedItemCount: 13`, `actualItemCount: 13`).
- `02_Video-Projects/028_A-Star-Is-Coming-Toward-Us/status.json` confirms OWB 028 identity (`What Happens When a Star Enters Our Solar System?`, air `2026-11-29`).
- Pre-edit `6bbbvfCx6zY` description: `1931` chars, already carried `More from the What Would Happen If… series: https://www.youtube.com/playlist?list=PLOw2VKzGCOWU` once above `Sources:`, did NOT contain `F-jImX5h7ws`.

### Signed-In Studio CDP 9223 Before-State (`6bbbvfCx6zY`)

- `/edit` read at `2026-11-29T18:59:46Z`: `VIDEO_PRIVACY_PUBLIC`, `VIDEO_STATUS_PROCESSED`, description `1931` chars (byte-identical to Data API).
- Running Test & Compare (`T028`, `videoCreatorExperiment`):
  - `experimentId`: `2`
  - `state`: `CREATOR_EXPERIMENT_STATE_STARTED`
  - `experimentStartTime`: `seconds: "1795370410"`, `nanos: 451606233`
  - `armCount`: `CREATOR_EXPERIMENT_ARM_COUNT_2` (`hasThumbnails: true`, `hasTitles: true`)
  - Arm 1: `What If Earth Stopped Spinning? (It's Already Slowing Down)` (`mqdefault_custom_1.jpg?v=6af308c9`)
  - Arm 2: `Earth's Day Used to Be 22 Hours (And It's Still Getting Longer)` (`mqdefault_custom_2.jpg?v=6af308c9`)
- `/editor` end screen read at `2026-11-29T18:59:57Z`: `startMs: 426299` (`426.299–446.299 s`):
  - Element 1: `id: 6240688411120120259` (`channelEndscreenElement.isSubscribe: true`, `offsetMs: 0`, `durationMs: 20000`, `left: 0.7039181`, `width: 0.15438597`, `top: 0.15825546`)
  - Element 2: `id: 16746466115345123421` (`playlistEndscreenElement.playlistId: PLOw2VKzGCOWU`, `offsetMs: 0`, `durationMs: 20000`, `left: 0.022807017`, `width: 0.322807`, `top: 0.13084112`)

## 2. Change Applied (`6bbbvfCx6zY` Only)

Added one line once above `Sources:` in Studio UI (`/video/6bbbvfCx6zY/edit`), preserving every other description byte, with **0 dialogs**:

```text
Next in the series, What Happens When a Star Enters Our Solar System?: https://www.youtube.com/watch?v=F-jImX5h7ws
```

- Exact live title matched the brief (`What Happens When a Star Enters Our Solar System?`).
- `T3cBBss1F60` (Titan) was **not** edited (its spoken handoff names Uranus, not Gliese).
- `oASsmqZfWU4` (Uranus) and `J2986` were **not** touched.

## 3. Post-Save Reload & Read-Back Verification

- **Data API v3 read-back (`2026-11-29T19:01:59Z`):**
  - `6bbbvfCx6zY` description: `2046` chars (`1931 -> 2046`, exact byte-for-byte match; inserted line count = `1`, positioned directly beneath the series playlist line and above `Sources:`).
  - `title`, `status` (`privacyStatus: public`, `publishAt: null`, `madeForKids: false`), `tags`, `categoryId`: **all byte-identical** to before-state.
  - `T3cBBss1F60` description: **byte-identical** to before-state.
  - `oASsmqZfWU4` status: still `private`, `publishAt: 2026-12-09T18:00:00Z`, `uploadStatus: processed`.
- **Studio CDP 9223 fresh reload read-back (`/editor` at `2026-11-29T19:02:10Z`, `/edit` at `2026-11-29T19:02:20Z`):**
  - Description: `2046` chars, byte-identical to expected description and Data API.
  - Title & privacy: unchanged.
  - End screen (`6bbbvfCx6zY`): **byte-identical** to before-state (`startMs: 426299`; Subscribe `6240688411120120259` + Playlist `PLOw2VKzGCOWU` `16746466115345123421`, both `offsetMs: 0`, `durationMs: 20000`, identical positions).
  - Running Test & Compare (`T028`): **unchanged to the nanosecond** (`experimentId: 2`, `CREATOR_EXPERIMENT_STATE_STARTED`, `experimentStartTime: 1795370410.451606233`, both arms and thumbnail versions `v=6af308c9` identical; only CDN signed query tokens `sqp`/`rs` rotated on reload).

## 4. Hold Retained for Uranus / Titan

`J4000` remains open-incomplete and is retained on a **typed `public` hold** (`--type public`, next verification `2026-12-09T18:05:00Z`, never date-released) until authenticated Data API v3 proves `oASsmqZfWU4` is `public` and matches `J2986` (OWB 033 Uranus long). Only then will Titan `T3cBBss1F60` receive its third end-screen element (at `565.433–585.433 s`, preserving Subscribe + `PLOw2VKzGCOWU`) and `Next in the series` description line.

## 5. Rollback Text (`6bbbvfCx6zY` Pre-Edit Description, `1931` chars)

```text
What if Earth stopped spinning? Right now the ground carries you east at 1,000 km/h — and Earth is already slowing down as the Moon pulls on it.

The speed you cannot feel, then what a sudden stop would do to the air, what a slow stop would do to the seas and the length of a day, and how the Moon is already braking the spin. Fossil corals, ancient eclipses and leap seconds are how we know the day has been changing.

0:00 What If Earth Stopped Spinning?
0:23 The Sudden Stop
1:33 The Speed You Cannot Feel
2:55 A Slow Stop
4:08 Earth Is Already Slowing
5:56 Keeping Score

More from the What Would Happen If… series: https://www.youtube.com/playlist?list=PLOw2VKzGCOWU

Sources: NASA GSFC Earth Fact Sheet (Williams), equatorial radius 6,378 km and a sidereal day of 23.93 hours, so the equator moves at about 1,670 km/h · NGA WGS 84, Earth is about 43 km wider across the equator than pole to pole · Stephenson, Morrison and Hohenkerk 2016 (Proceedings of the Royal Society A), the day lengthens by about 1.8 milliseconds a century · Wells 1963 (Nature), Middle Devonian corals show about 400 daily growth lines a year · Dickey et al. 1994 (Science), the Moon recedes by about 3.8 cm a year · IERS Bulletin C and NIST, 27 leap seconds from 1972 to 31 December 2016.

Images and footage courtesy of NASA (DSCOVR/EPIC, GSFC, ISS, Apollo, Armstrong) and NASA/JPL (PIA00271, PIA22223, PIA22929, PIA23791, PIA24573; Bennu journey plate is an artist's impression). Also ESA (Alexander Gerst ISS timelapses), ESO (Paranal star trails, La Silla timelapse), NOAA (2024 eclipse) and NIST (atomic clocks). Other plates: a Metropolitan Museum of Art cuneiform tablet, a Foucault pendulum, a portrait of Léon Foucault, fossil corals, the Bay of Fundy, and pāhoehoe lava.

Pictures: AI-generated scenes and custom code graphics alongside NASA, ESA, ESO, NOAA and NIST imagery. Facts: every number is checked against the sources listed above.
```

## 6. Post-Edit Description (`6bbbvfCx6zY`, `2046` chars)

```text
What if Earth stopped spinning? Right now the ground carries you east at 1,000 km/h — and Earth is already slowing down as the Moon pulls on it.

The speed you cannot feel, then what a sudden stop would do to the air, what a slow stop would do to the seas and the length of a day, and how the Moon is already braking the spin. Fossil corals, ancient eclipses and leap seconds are how we know the day has been changing.

0:00 What If Earth Stopped Spinning?
0:23 The Sudden Stop
1:33 The Speed You Cannot Feel
2:55 A Slow Stop
4:08 Earth Is Already Slowing
5:56 Keeping Score

More from the What Would Happen If… series: https://www.youtube.com/playlist?list=PLOw2VKzGCOWU
Next in the series, What Happens When a Star Enters Our Solar System?: https://www.youtube.com/watch?v=F-jImX5h7ws

Sources: NASA GSFC Earth Fact Sheet (Williams), equatorial radius 6,378 km and a sidereal day of 23.93 hours, so the equator moves at about 1,670 km/h · NGA WGS 84, Earth is about 43 km wider across the equator than pole to pole · Stephenson, Morrison and Hohenkerk 2016 (Proceedings of the Royal Society A), the day lengthens by about 1.8 milliseconds a century · Wells 1963 (Nature), Middle Devonian corals show about 400 daily growth lines a year · Dickey et al. 1994 (Science), the Moon recedes by about 3.8 cm a year · IERS Bulletin C and NIST, 27 leap seconds from 1972 to 31 December 2016.

Images and footage courtesy of NASA (DSCOVR/EPIC, GSFC, ISS, Apollo, Armstrong) and NASA/JPL (PIA00271, PIA22223, PIA22929, PIA23791, PIA24573; Bennu journey plate is an artist's impression). Also ESA (Alexander Gerst ISS timelapses), ESO (Paranal star trails, La Silla timelapse), NOAA (2024 eclipse) and NIST (atomic clocks). Other plates: a Metropolitan Museum of Art cuneiform tablet, a Foucault pendulum, a portrait of Léon Foucault, fossil corals, the Bay of Fundy, and pāhoehoe lava.

Pictures: AI-generated scenes and custom code graphics alongside NASA, ESA, ESO, NOAA and NIST imagery. Facts: every number is checked against the sources listed above.
```
