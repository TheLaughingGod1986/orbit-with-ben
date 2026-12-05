# Live fix result: OWB two approved source-link additions (J4577)

- **Authorization:** Chief (`claude`) approval of J4556's two source-link additions (`05_Analytics/live_fixes/2026-12-03.md`, exact text and precondition hashes in `05_Analytics/live_fixes/2026-12-03_J4556_proposals.json`, PR #1668 merged).
- **Worker:** `gemini` on Mac mini, 3 Dec 2026.
- **Channel:** Orbit With Ben (`UC_esArsDKd3GJvOkeO0DUog`, `@orbitwithben`), verified via authenticated YouTube Data API v3 (`channels.list`, `videos.list`) and signed-in YouTube Studio (`ytcfg.get('CHANNEL_ID')` + `get_creator_videos`).
- **Scope & policy:** Applied only the two approved source-link line blocks directly after the existing `Sources:` paragraph on `aAUgIGEuPwQ` and `GbELka8Yu9U`. No other field changed (titles, tags, categories, languages, privacy, schedule, audience, Related videos, `videoCreatorExperiment`, spoken text, video files, manifests, and Buffer untouched). No public watch/Shorts page opened. No account switching. £0 spend. Local raw pre/post snapshots retained on the Mini in `~/_desk/J4577/`.

## 1. Pre-edit verification (`14:58:10Z` Data API v3; `15:01:29Z`–`15:01:31Z` Studio)

| Video | Title | Privacy / Status / Audience | Related video | `videoCreatorExperiment` | Pre-edit length | Pre-edit SHA-256 | Precondition match |
|---|---|---|---|---|---|---|---|
| `aAUgIGEuPwQ` | The Nearest Star Is a Cherry Past Cairo. How Do We Know? | `public` / `processed` / `madeForKids: false` (`VIDEO_TARGETED_AUDIENCE_ALL`) | `c5AdqQsnnys` | `{}` (none running) | 697 chars | `b54f0b5a1c6e02d5aa36175bcb499d35db40f910c9f794680cf006cbe651bb86` | Exact match (API + Studio Creator API + Studio DOM) |
| `GbELka8Yu9U` | Why Is Jupiter Beside the Moon on November 30? | `public` / `processed` / `madeForKids: false` (`VIDEO_TARGETED_AUDIENCE_ALL`) | `-jmMROGoZCM` | `{}` (none running) | 1,737 chars | `09090b6d04adde26d8223ced0649b4dc2c54b651dc15140688e8d2a4ea47e54b` | Exact match (API + Studio Creator API + Studio DOM) |

## 2. Approved edits applied (`15:02:29Z`)

Executed `07_Content-Ops/scripts/redescribe-videos.ts` (dry-run verified first, then live run) against authenticated Orbit With Ben Data API v3 (`UC_esArsDKd3GJvOkeO0DUog`), with exact byte-for-byte pre-assertion against `2026-12-03_J4556_proposals.json`:

1. **`aAUgIGEuPwQ` (`+88` chars):** inserted immediately after the `Sources:` paragraph, before the blank line preceding `Pictures:`:
   ```text
   https://doi.org/10.1051/0004-6361/202243940
   https://doi.org/10.1051/0004-6361/201629930
   ```
2. **`GbELka8Yu9U` (`+253` chars):** inserted immediately after the `Sources:` paragraph, before the blank line preceding `Image credits:`:
   ```text
   https://ssd.jpl.nasa.gov/horizons/
   https://svs.gsfc.nasa.gov/5587/
   https://science.nasa.gov/jupiter/jupiter-facts/
   https://science.nasa.gov/moon/facts/
   https://science.nasa.gov/solar-system/skywatching/whats-up-november-2026-skywatching-tips-from-nasa/
   ```

*(Note: `redescribe-videos.ts`'s immediate sub-second GET returned pre-propagation text due to YouTube API eventual consistency; fresh Data API v3 and fresh Studio reload read-backs below confirm full propagation.)*

## 3. Fresh reload & read-back verification (`15:02:49Z` Data API v3; `15:03:23Z`–`15:03:24Z` Studio)

| Video | Post-edit length | Post-edit SHA-256 | Exact match to `2026-12-03_J4556_proposals.json` | Studio DOM == Creator API == Data API v3 | Other API field diffs | Related video | `videoCreatorExperiment` | Studio Save disabled |
|---|---|---|---|---|---|---|---|---|
| `aAUgIGEuPwQ` | 785 chars (`+88`) | `24b9d06a996a4470ea02724f44ce1e960f83cb73d91a10017f32e02f7e95d7dc` | Yes | Yes | None (`{}`) | `c5AdqQsnnys` (unchanged) | `{}` (unchanged) | `true` |
| `GbELka8Yu9U` | 1,990 chars (`+253`) | `26af71a02971ca0035ab74c3bf202b35e94688c8af05dcb94b90988c498d2c6b` | Yes | Yes | None (`{}`) | `-jmMROGoZCM` (unchanged) | `{}` (unchanged) | `true` |

## 4. Operational note (Studio CDP browser mapping)

During preflight channel verification, CDP port `9223` had channel `UCu94mInMFosxu3W0H6jlI6Q` active while CDP port `9224` had Orbit With Ben (`UC_esArsDKd3GJvOkeO0DUog`) active. No account switching was performed; the existing Studio tab on `9223` was left on its original edit URL, and the existing Orbit Studio tab on `9224` was reused read-only (zero new tabs opened) for preflight and post-edit fresh-reload verification and then returned to `/channel/UC_esArsDKd3GJvOkeO0DUog`.

## 5. Sanitized receipt

- `05_Analytics/live_fixes/2026-12-03_J4577_RESULT.json`
