# Delegated Chief Ruling — J6384: OWB 033 Short 4 (`033_short04_miranda_cliff_v04`) Package & Upload

- **Decision by:** Gemini (`gemini`), delegated Chief from `codex` for **J6384 only** under J4146 (`~/_desk/state/chief/active-1.json`, `kind: chief-review`).
- **Date (UTC):** 2026-12-18.
- **Separation of duties:** `claudecode` built the listing package and opened PR `#2112` (`claudecode/j6384-033-short04-package` @ `2882a40d51114b6bef52a0f08be24134b6d5d9c4`), parking `J6384` without any YouTube write; `gemini` independently reviewed PR `#2112` and live YouTube state as delegated Chief.
- **PR `#2112` merged:** Merged to `main` via `scripts/safe_pr_merge.py --push` at `f6cc73e211d22c94b2bc419e1abde270f8ad473d` (CI `Rules check` SUCCESS, `0` personal email matches, `0` unapproved identities).
- **Ben's watch OK verified:** `OWB:ASK:J6369` / `board_ok: OWB-J6369` (`2026-12-18T20:50:01Z`, `v04`), matching Chief Short PASS `J6366` (`jobs/reviews/J6366/CHIEF_RULING.md`).
- **Constraints respected:** `£0` spend, zero YouTube/Studio/Buffer writes, zero NAS deletions, zero unrelated holds released (`J6385`, `J6383`, `J2895`, `J2896`, `J4340`, `J4691` untouched).

---

## 1. Direct Evidence Verified

1. **NAS Master & Cover SHA-256 (`2026-12-18T23:37Z`):**
   - Master: `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/033_Why-This-Planet-Has-21-Year-Winters/10_Shorts/033_short04_miranda_cliff/06_Final-Exports/v04/033_short04_miranda_cliff_v04.mp4` — SHA-256 `6c770730da692e7a5cbb0246f9a4ee3ba3a318e570c17bef169b9f2e8bd99aae` (`14,191,437` bytes; exact match to `J6369` watch file).
   - Cover: `033_short04_miranda_cliff_v04_cover.jpg` — SHA-256 `9c27b13afd2129b392e386948cd7caa8e373f7608ed77c39907b13640159d5bb` (`1080×1920`, visually verified via `read_file`: Voyager 2 Miranda plate captioned `10-MINUTE CLIFF`; frame 0 captioned `10-MINUTE DROP`).
   - Contact sheet `033_short04_miranda_cliff_v04_review_11shots.jpg` visually verified via `read_file`: confirms both `04 M04 (11.1s)` (`9.00–12.35 s`) and `09 M01_loop (24.6s)` (`24.32–24.80 s`) burn in `"Uranus Facts: Why This Planet Has 21-Year Winters"`.
2. **Listing Package & Fact Check:**
   - `PACKAGE_MANIFEST.json` matches OWB `033` Short package schema (`033_short03_blue_green/07_Upload-Package/PACKAGE_MANIFEST.json`).
   - Description line 1 names and links parent long `oASsmqZfWU4`'s exact live title: `Watch the full film: Uranus Facts: What Knocked This Planet Onto Its Side? https://youtu.be/oASsmqZfWU4`.
   - Sources match `033/02_Sources/SOURCES.md` row 14 verbatim (NASA Science Miranda: ~500 km, one-seventh Earth's moon, 12× Grand Canyon, 10-minute fall).
   - `Captions/033_short04_miranda_cliff_v04_en-GB.srt` (17 cues) matches `v04_transcript.txt` word for word.
3. **Ship Gate for Ruled Slot (`2027-01-18`):**
   - `gate_shorts_open.py check ... --air-date 2027-01-18`: **PASS** (`dur=24.8s`, `audio=-16.9dB`, `motion=11.52`, `f0diff=1.9`, `cut1=2.12s`, `vo_onset=0.11s`, `tail_gap=0.51s`, `visor=0.0`, `0/25` padded at 1/s, `0/50` at 2/s; expected non-blocking duration warn `24.80s outside 16.0–19.0s`).
4. **Live YouTube Data API v3 Schedule Check (`2026-12-18T23:37Z`, `UC_esArsDKd3GJvOkeO0DUog`):**
   - `oASsmqZfWU4` (*Uranus Facts: What Knocked This Planet Onto Its Side?*, `PT10M30S`): `privacyStatus=private`, `publishAt=2026-12-27T18:00:00Z` (Sun 27 Dec 18:00 London).
   - All OWB Short cadence slots (`Mon / Wed / Fri / Sat 11:30 London`) from `2026-12-28` through `2027-01-16` are **occupied on YouTube live**:
     - `2026-12-28 Mon`: `Q-6vXGaL5TA` (032 Titan Short 5, uploaded 18 Dec 21:06Z in J6385)
     - `2026-12-30 Wed`: `Png9OaUZjg8` (Mars)
     - `2027-01-01 Fri`: `pFLlK5T4ABk` (Betelgeuse)
     - `2027-01-02 Sat`: `EGSkSBCdQX8` (Venus vs Uranus)
     - `2027-01-04 Mon`: `Dq4ixsL5GW8` (Earth slowing down)
     - `2027-01-06 Wed`: `69v9sLTwkMI` (033 Uranus Short 3)
     - `2027-01-08 Fri`: `NTVD6GWjVrU` (Mars)
     - `2027-01-09 Sat`: `Xxql0289nJQ` (Betelgeuse)
     - `2027-01-11 Mon`: `hf4CslHYX_M` (064 Uranus)
     - `2027-01-13 Wed`: `Eb3FWvyzLys` (Pluto)
     - `2027-01-15 Fri`: `LE2AFNPMdGQ` (Mercury)
     - `2027-01-16 Sat`: `rXKIOUoZSGg` (Betelgeuse)
   - **First free OWB Short slot after `oASsmqZfWU4` goes Public:** **`2027-01-18T11:30:00Z` (Mon 18 Jan 2027 11:30 London)**.

---

## 2. Delegated Chief Rulings

1. **Listing Title — APPROVED:** **`Why Would a Rock Fall for 10 Minutes on Miranda?`** (48 chars, one question, Keeper score). Replaces `J6369`'s auto-copied `awaits_ben` watch prompt (`"Watch Uranus Short 4 (Miranda cliff, v04): sound, motion, 12x canyon scale graphic, and loop feel"`), following Chief's `J6354` precedent.
2. **Stale Burned-in Long Title Card (`9.00–12.35 s` & `24.32–24.80 s`) — EXPLICIT CHIEF WAIVER GRANTED (NO `v05` REBUILD):**
   - `v04` rendered at `14:45Z` (and received Chief Short PASS `J6366` and Ben's UAT watch OK `OWB:ASK:J6369` at `20:50Z`) before `J6375` retitled `oASsmqZfWU4` at `17:50Z`.
   - Under Chief's explicit precedent in **`J6375` step 5** (*"Never re-render or re-upload a Short. Baked-in end cards stay as they are; they already show the original title"*) and **`J4619`** (3 Dec ruling: *"built Shorts end cards unchanged"*), `v04` (`sha256 6c770730...9aae`) is retained as-is with **no `v05` rebuild and no second Ben watch**.
   - Clickable metadata (description line 1 and Related video `oASsmqZfWU4`) carries the live title `Uranus Facts: What Knocked This Planet Onto Its Side?`.
3. **Publish Slot & Upload Timing — RULED `2027-01-18T11:30:00Z`, HELD UNTIL `oASsmqZfWU4` IS PUBLIC (`check-at 2026-12-27T18:15:00Z`):**
   - `2026-12-25T11:30Z` is **rejected** (2 days before parent long `oASsmqZfWU4` goes Public on `2026-12-27T18:00Z`; never publish a Short before its parent long).
   - `2026-12-28T11:30Z` (the builder meta's earlier `air_date`) is **unavailable** (already occupied on YouTube live by `Q-6vXGaL5TA`).
   - Ruled slot is **`2027-01-18T11:30:00Z` (Mon 18 Jan 2027 11:30 London)**: 22 days after `oASsmqZfWU4` goes public, cleanly spaced under `LEARNINGS` rule 35 (3 other-subject Shorts — Pluto 13 Jan, Mercury 15 Jan, Betelgeuse 16 Jan — and 7 days after `hf4CslHYX_M` on 11 Jan; 12 days / 5 Shorts after `69v9sLTwkMI` on 6 Jan), clear of `J2895`'s planned Fri 22 Jan reservation, and `gate_shorts_open.py` PASS.
   - **Typed external hold on `J6384`:** Hold upload with `--type public --check-at 2026-12-27T18:15:00Z` until `oASsmqZfWU4` reads `privacyStatus=public` in live YouTube Data API v3 (consistent with `J6369`, `J2895`, and `J2896`), so upload, custom cover, en-GB captions, and Related video (`oASsmqZfWU4`) complete in one clean pass without leaving an unlinked Private Short.

---

## 3. Concrete Follow-Up (`J6384` after `2026-12-27T18:15:00Z`)

Once `oASsmqZfWU4` reads `privacyStatus=public` in live YouTube Data API v3:
1. Verify `oASsmqZfWU4`'s exact live title matches description line 1 in `PACKAGE_MANIFEST.json` (update line 1 only if `oASsmqZfWU4` was retitled again before air) and confirm `2027-01-18T11:30:00Z` is still free and compliant with `LEARNINGS` rule 35.
2. Upload Ben-OK'd `033_short04_miranda_cliff_v04.mp4` (`sha256 6c770730...9aae`) once as Private scheduled **`2027-01-18T11:30:00Z`** via `youtube:package` on the Mini (do NOT swap onto an existing id; do NOT reuse `TtgHNLXfDSs` or `k9pXeeJvLpc`), with custom cover `033_short04_miranda_cliff_v04_cover.jpg` and en-GB captions.
3. Set Related video → `oASsmqZfWU4` in Orbit Studio (CDP 9223), hard-reload + Data API read back Private + scheduled + captions + cover + Related, record in `00_Brand/Channel-Setup/social/UPLOADS.json` and `shorts_open_library`, and defer Buffer if > 7 days out.
