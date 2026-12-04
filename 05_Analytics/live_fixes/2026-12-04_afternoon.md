# Orbit live listing audit, 4 December 2026 afternoon (J4744, Mac mini)

Read-only check of the latest **10 public uploads** (3 longs, 7 Shorts) on Orbit With Ben (`UC_esArsDKd3GJvOkeO0DUog`). Nothing was changed in YouTube Studio, the Data API or Buffer. No watch page was opened or played.

**Result: 2 fixes proposed, both on the new Short `5qw8oW5Pwpc`, which went public at 11:30Z today.** Its Studio Related video is empty, and its description has no link to its long `G5uMANXHtNU`. The rule calls for both: studio/RULES.md "Keeper score" and STUDIO_PLAYBOOK.md line 421 say the Related video and the description link go to the matching long. The J0216 test exception ended on 20 Nov. The other 9 videos are unchanged since J4694 (02:14Z today), counting the J4699 Roman source-link fix, which is still live. J4744 is blocked `parked for Chief: live fixes`.

## What changed since J4694

- **New #1:** `5qw8oW5Pwpc` *What Happens When Earth's Magnetic Field Flips?* (Short, 0:34), public `2026-12-04T11:30:33Z`. `_dVWVUnbDzA` drops out to #11.
- **`71tXqugE-AI`:** the description SHA-256 reads `56ea115be5d5...`, the J4699 post-edit hash. The fix is still live.
- **Other 8 carried-over videos:** titles and description SHA-256 match the J4694 evidence exactly.

## Evidence

- **Data API v3** (`2026-12-04T14:10Z`): uploads playlist (50 items). Privacy, publish time, title, description and duration come from here.
- **Studio CDP 9223** (`14:11:59Z`–`14:14:17Z`): a temporary tab under `desk-lock studio`. The 7 Shorts' `/edit` pages give `get_creator_videos` → `videoLinkageShortsAttribution`. The 3 longs' `/editor` pages give `get_creator_endscreens`. Raw dumps are in `~/_desk/J4744/` and are not committed.
- **Source URLs** (48 non-YouTube links across all 10): 40 return HTTP 200 with a browser UA. 6 DOIs return the publisher's scripted-fetch 403, and every one of them resolves 200 through `doi.org/api/handles/<doi>`. ScienceDirect returns 403, which is inconclusive and the same as earlier runs. `svs.gsfc.nasa.gov/5587/` (on `GbELka8Yu9U`) refused the connection from the Mini on IPv4 and IPv6 at 14:15Z. The whole SVS host was refusing connections, not just this page. J4694 read it at 200 at 02:14Z, so I treat it as a site outage and propose no fix. The new Short's 3 sources (NASA Science, BGS, NASA 2020) all return 200.
- **Chapters:** the 3 longs' descriptions are byte-identical to J4694, which checked every chapter stamp against `cuts_v02.json`/`cuts_v03.json` this morning. I did not check them again.

## Ten-video check

| # | Video | Public since (UTC) | Chapters | Sources | End screen / Related (Studio, today) | Fix? |
|---|---|---|---|---|---|---|
| 1 | `5qw8oW5Pwpc` What Happens When Earth's Magnetic Field Flips? (short, 0:34) | 2026-12-04T11:30:33Z | n/a | 3/3 200 | **Related: none set** (no `videoLinkageShortsAttribution`; UPLOADS.json `relatedStatus: pending_studio`, `relatedVideoId: G5uMANXHtNU`). **No description link to the long** | **yes (2)** |
| 2 | `71tXqugE-AI` Roman Telescope (short, 0:19) | 2026-12-03T11:30:17Z | n/a | 5 NASA URLs live (J4699), 200 | Related = `ziKBPJ6FY0U` | no |
| 3 | `G5uMANXHtNU` Magnetic Field Flips (long, 9:31) | 2026-12-02T18:00:08Z | 7/7 (J4694, unchanged) | Science DOI 403 / handle 200; rest 200 | Subscribe + playlist `PLOw2VKzGCOWU`, 20 s | no |
| 4 | `BLCuJ4EKic4` Titan Short (0:31) | 2026-12-02T11:30:03Z | n/a | all 200 | Related = `T3cBBss1F60` | no |
| 5 | `xvarZP2aYyE` Gliese 710 comets (0:23) | 2026-11-30T11:30:05Z | n/a | A&A DOI 403 / handle 200; rest 200 | Related = `F-jImX5h7ws` | no |
| 6 | `F-jImX5h7ws` Star Enters Our Solar System (long, 8:18) | 2026-11-29T18:00:15Z | 7/7 (J4694, unchanged) | A&A + Science DOIs 403 / handles 200; rest 200 | Subscribe + playlist `PLOw2VKzGCOWU`, 20 s | no |
| 7 | `MScK2CK2ZFg` 2027 eclipse (0:18) | 2026-11-28T11:30:18Z | n/a | all 200 | Related = `VBaYRPp85Sw` | no |
| 8 | `aAUgIGEuPwQ` Nearest Star cherry (0:24) | 2026-11-27T11:30:05Z | n/a | 2 A&A DOIs 403 / handles 200 | Related = `c5AdqQsnnys` | no |
| 9 | `GbELka8Yu9U` Jupiter beside the Moon (0:20) | 2026-11-26T11:30:39Z | n/a | SVS host refusing connections at 14:15Z (200 at 02:14Z); rest 200 | Related = `-jmMROGoZCM` | no |
| 10 | `T3cBBss1F60` Landed on Titan (long, 9:46) | 2026-11-25T18:00:24Z | 7/7 (J4694, unchanged) | ScienceDirect 403 (inconclusive); rest 200 | Subscribe + playlist `PLOw2VKzGCOWU`, 20 s | no |

The 3 longs' end screens still match J4694: Subscribe and the series playlist for 20 s, with no "Best for viewer" element.

## Exact proposed fixes: `5qw8oW5Pwpc`

### 1. Studio Related video

Set the Related video in Studio to `G5uMANXHtNU`, *What Happens When Earth's Magnetic Field Flips? (183 Times So Far)*. This is the long registered in `00_Brand/Channel-Setup/social/UPLOADS.json` (`videos.5qw8oW5Pwpc.relatedVideoId`) and in its `PACKAGE_MANIFEST.json`. Afterwards set `relatedStatus` to set in UPLOADS.json.

### 2. Description link to the long

- **Live description precondition:** 1,721 chars, SHA-256 `69af643f4933f4ee76255e777027d0166035e7ca83c73d0bda9e0de24db1f9b4`. This matches the package's `PACKAGE_MANIFEST.json` description byte for byte, so the gap came from the package and was not a hand edit.
- **Proposed description:** 1,876 chars, SHA-256 `d927001fa1a31f2ae9fc6a2fbdb87c3ac0eb385acee3aab7969a72f2c2deea43`. The full text is in `2026-12-04_J4744_proposals.json`.
- **Minimal edit:** keep the whole description verbatim. Insert this one paragraph after the second paragraph and before `Sources:`, with a blank line on each side, which is the same position as `GbELka8Yu9U` and `71tXqugE-AI`:

```text
Watch the full magnetic field film next: What Happens When Earth's Magnetic Field Flips? (183 Times So Far) (https://www.youtube.com/watch?v=G5uMANXHtNU)
```

No change to the title, tags, sources, credits, disclosure, privacy or thumbnail. No Test & Compare runs on a Short.
