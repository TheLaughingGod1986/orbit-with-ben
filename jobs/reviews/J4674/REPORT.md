# J4674 — Facebook Reels live test with Meta's AI label (FOH St Nazaire clip)

- **Date:** 2026-12-04 (UTC)
- **Worker:** `gemini` (Mac mini specialist worker; Chief is `codex` for Field Order History)
- **Authorisation:** J4674 brief released by Chief (`claude`, 2026-12-03 23:25Z), J4564 / OWB PR #1681 merged 3 Dec 2026, Ben watch OK 2026-12-02T18:10:11.588Z on `WW2:ASK:J4417` (`board_ok WW2-J4417`, `ww2#263`)
- **Spend:** £0

## 1. Read-only `meta-check` (all three channels)

Ran `npx tsx --env-file=<credentials file> scripts/buffer-mirror.ts meta-check` from `07_Content-Ops`. All three channels returned `ok: true`, `missingScopes: []`, `problems: []`, `expiresAt: null`:

| Channel | Page ID | Page Name | Scopes | Result |
|---|---|---|---|---|
| `owb` | `1285932871266399` | `Orbit with Ben` | `pages_show_list`, `business_management`, `pages_read_engagement`, `pages_manage_posts`, `public_profile` | PASS (`ok: true`) |
| `hos` | `1339367735920164` | `History of Science` | `pages_show_list`, `business_management`, `pages_read_engagement`, `pages_manage_posts`, `public_profile` | PASS (`ok: true`) |
| `ww2` | `1402202226319594` | `Field Order History` | `pages_show_list`, `business_management`, `pages_read_engagement`, `pages_manage_posts`, `public_profile` | PASS (`ok: true`) |

## 2. Cleared old Buffer Facebook draft and ledger entry

- Verified Buffer post `6b107d4506e10dd98ff77e63` status was `draft` before deletion.
- Deleted Buffer draft `6b107d4506e10dd98ff77e63` via FOH Buffer API (`BUFFER_WW2_API_KEY`); verified post-delete status is `null`.
- Verified untouched Buffer records remained `sent`:
  - Instagram clip `6b107d44b6b3a83225b00ffb`: `sent`
  - Facebook long-film link post `6b107d47b6b3a83225b010b5`: `sent`
- Removed only `videos.cc6507acaf8.channels.facebook` in `00_Brand/Channel-Setup/social/ww2/BUFFER_POSTS.json` before posting. No other record changed.

## 3. Sent St Nazaire clip `cc6507acaf8` via Meta Reels API (`post --channel ww2`)

- **Clip file:** `/Volumes/data/studio-live/ww2/02_Video-Projects/005_St-Nazaire-Raid-HMS-Campbeltown-Dry-Dock/Social/social_01_v01/ww2_005_st_nazaire_social_01_v01.mp4`
- **SHA-256:** `c6507acaf8c6c07c65fce26b1a1c8f1810f0e20ecfe34ffbbd343b14dbb7b487` (`8,136,339` bytes; clip record ID `cc6507acaf8`)
- **Parent long:** `aW1cF9DPcY8` (*St Nazaire Raid: Disguised as a German Warship*, Public on Field Order History `UCu94mInMFosxu3W0H6jlI6Q`)
- **Caption file:** `ww2/02_Video-Projects/005_St-Nazaire-Raid-HMS-Campbeltown-Dry-Dock/Social/social_01_v01/ww2_005_st_nazaire_social_01_CAPTIONS.json`
- **Disclosure file:** `ww2/02_Video-Projects/005_St-Nazaire-Raid-HMS-Campbeltown-Dry-Dock/Social/social_01_v01/ww2_005_st_nazaire_social_01_DISCLOSURE.json` (`isAiGenerated: true`)
- **Scheduled time:** `2026-12-04T00:47:00.000Z` (~31 min lead from send at `00:16Z`)
- **Dry-run:** PASS (`errors: []`, `warnings: []`, `held: null`; Instagram skipped as already in Buffer, Facebook routed to `meta:1402202226319594` with `metadata.facebook: { type: "reel", isAiGenerated: true }`).
- **Live send:** PASS
  - `instagram`: skipped (`already in Buffer for this clip`)
  - `facebook`: created `meta:2961724417539439` (`ok: true`)
  - R2 hosted URL: `https://pub-01001dd688b44d358058422d37345434.r2.dev/social/ww2/cc6507acaf8-c9d0e9eba994d694.mp4`
  - `meta-api.ts` sent `upload_phase: "finish"`, `video_state: "SCHEDULED"`, `scheduled_publish_time: 1796345220`, `is_ai_generated: true`; Meta returned `success: true`.

## 4. Graph API v27.0 read-back (no browser opened)

- `GET /v27.0/2961724417539439?fields=id,status,description,created_time,published,from,permalink_url` -> HTTP 200:
  - `id`: `2961724417539439`
  - `from`: `{ "name": "Field Order History", "id": "1402202226319594" }`
  - `status.video_status`: `ready`
  - `status.uploading_phase`: `complete` (`bytes_transferred: 8136339`)
  - `status.processing_phase`: `complete`
  - `status.publishing_phase`: `status: complete`, `publish_status: scheduled`, `publish_time: 2026-12-04T00:47:00+0000`
  - `status.copyright_check_status`: `status: complete`, `matches_found: false`
  - `published`: `false`
  - `permalink_url`: `/reel/2961724417539439/`
  - `description`: exact Facebook caption including `https://youtu.be/aW1cF9DPcY8`, `"Narrated with an AI version of my voice."`, and `#WW2 #MilitaryHistory #StNazaire`.
- `GET /v27.0/1402202226319594/scheduled_posts` -> HTTP 200: scheduled post `1402202226319594_122098140693572909`, `scheduled_publish_time: 1796345220` (`2026-12-04T00:47:00+0000`), `is_published: false`, target `https://www.facebook.com/reel/2961724417539439/`.
- `metaClient.getPostStatus("meta:2961724417539439")` -> `"scheduled"`.
- **Note on `is_ai_generated` Graph API read-back:** `is_ai_generated: true` was sent and accepted on `POST /v27.0/1402202226319594/video_reels` (`upload_phase: "finish"`). On read-back, `is_ai_generated` is not an exposed GET field in Graph API v27.0 (`GET /v27.0/2961724417539439?fields=id,is_ai_generated` and `GET /v27.0/1402202226319594_122098140693572909?fields=id,is_ai_generated` both return HTTP 400 `(#100) Tried accessing nonexisting field (is_ai_generated)`). No browser was opened on any public post.
- **Ledger verification:** `00_Brand/Channel-Setup/social/ww2/BUFFER_POSTS.json` records `videos.cc6507acaf8.channels.facebook = { "postId": "meta:2961724417539439", "recordedAt": "2026-12-04T00:16:41.976Z", "dueAt": "2026-12-04T00:47:00.000Z" }`. `instagram` (`6b107d44b6b3a83225b00ffb`) and `link-aW1cF9DPcY8` (`6b107d47b6b3a83225b010b5`) are untouched.

## Next step for Chief / Ben

1. Chief review and merge this PR and the companion `ww2` film-005 receipt PR.
2. Ben to check the published Reel on the Field Order History Facebook Page at or after `2026-12-04T00:47:00Z` (`https://www.facebook.com/reel/2961724417539439/`) to visually confirm Meta's public "AI info" label displays as expected, completing J4564 switch-on verification.


## J4684 follow-up — 4 December 2026

Publication confirmed by fresh Graph GET at 00:52:21Z: published=true, correct Field Order History Page, publishing complete, publish_time 00:47:01Z. Visible AI label remains UNVERIFIED. Meta Business Suite redirected to its login page (“Log in to Business Tools from Meta”); no Facebook login session in any of the three studio browser profiles. Ben’s own Meta sign-in is required for admin inspection; no new approval gate. Keep J4674 and broad switch-on held. Accepted AI finish parameter and unsupported GET-field responses do not establish a visible label or universal write-only semantics. Full sanitized evidence: `jobs/reviews/J4684/`; cropped login screenshot retained locally at `~/_desk/evidence/J4684/admin-login-required.png` outside git. No public Reel opened/played, no live changes, £0 spend.
