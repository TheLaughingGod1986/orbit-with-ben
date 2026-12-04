# J4564 Switch-On Live Test Record (executed under J4674)

- **Executed:** 2026-12-04T00:14Z–00:17Z by `gemini` (Mac mini specialist worker)
- **Meta token verification (`buffer-mirror.ts meta-check`):** PASS (`ok: true`, `missingScopes: []`, `expiresAt: null`) for all three channels:
  - `owb`: Page `1285932871266399` (`Orbit with Ben`)
  - `hos`: Page `1339367735920164` (`History of Science`)
  - `ww2`: Page `1402202226319594` (`Field Order History`)
- **Live test clip:** Field Order History film `005` (*St Nazaire Raid: Disguised as a German Warship*, parent long `aW1cF9DPcY8`), clip `cc6507acaf8` (`ww2_005_st_nazaire_social_01_v01.mp4`, sha256 `c6507acaf8c6c07c65fce26b1a1c8f1810f0e20ecfe34ffbbd343b14dbb7b487`).
- **Pre-send cleanup:** Deleted old Buffer Facebook draft `6b107d4506e10dd98ff77e63` (verified `null`) and cleared only `videos.cc6507acaf8.channels.facebook` in `00_Brand/Channel-Setup/social/ww2/BUFFER_POSTS.json`. Instagram (`6b107d44b6b3a83225b00ffb`) and Facebook link post (`6b107d47b6b3a83225b010b5`) left untouched (`sent`).
- **Meta Reels API result:** Scheduled Reel `meta:2961724417539439` (scheduled post `1402202226319594_122098140693572909`) on Field Order History (`1402202226319594`) for `2026-12-04T00:47:00Z` with `is_ai_generated: true` sent and accepted on `POST /v27.0/1402202226319594/video_reels` (`upload_phase: "finish"`).
- **Graph API v27.0 read-back:** `video_status: "ready"`, `uploading_phase: "complete"` (`8136339` bytes), `processing_phase: "complete"`, `publishing_phase.publish_status: "scheduled"`, `publish_time: "2026-12-04T00:47:00+0000"`, `copyright_check_status.matches_found: false`, `permalink_url: "/reel/2961724417539439/"`. Note: these tested GET requests do not expose `is_ai_generated` on Graph API v27.0 (`GET ?fields=id,is_ai_generated` returns HTTP 400 `#100 nonexisting field` on both Video and Post nodes). No browser opened.
- **Verification pending Ben:** Visually confirm Meta's public "AI info" label on Field Order History Reel `2961724417539439` at or after `2026-12-04T00:47:00Z`. Full details: `jobs/reviews/J4674/REPORT.md`.


## J4684 follow-up — 4 December 2026

Publication confirmed by fresh Graph GET at 00:52:21Z: published=true, correct Field Order History Page, publishing complete, publish_time 00:47:01Z. Visible AI label remains UNVERIFIED. Meta Business Suite redirected to its login page (“Log in to Business Tools from Meta”); no Facebook login session in any of the three studio browser profiles. Ben’s own Meta sign-in is required for admin inspection; no new approval gate. Keep J4674 and broad switch-on held. Accepted AI finish parameter and unsupported GET-field responses do not establish a visible label or universal write-only semantics. Full sanitized evidence: `jobs/reviews/J4684/`; cropped login screenshot retained locally at `~/_desk/evidence/J4684/admin-login-required.png` outside git. No public Reel opened/played, no live changes, £0 spend.
