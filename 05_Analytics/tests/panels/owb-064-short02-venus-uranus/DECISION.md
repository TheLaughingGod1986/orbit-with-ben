# Packaging Panel Decision — OWB 064 Short 2 (*Why Is Venus 464°C While Uranus Drops to −224°C?*) (`J4572`)

- **Date:** 2026-12-03
- **Job:** `J4572` (`macbook-2`; worker panel synthesis — **the Chief's PASS stands on this `DECISION.md`**; ordinary worker synthesis does not issue Chief PASS, merge PRs, reopen `J4102`, or touch YouTube)
- **Refs:** `J4102` (blocked delivery/upload job), `J3904` (Ben OK `OWB-J3904` / `OWB:ASK:J3904`, `2026-11-29T12:18:24.877Z`), `J3957` (independent KEEP), `J4285` (reserved slot `2027-01-02T11:30:00.000Z`), PR `#1671` (merged `dff0515ed1`), `J4569`, `J4570`, `J4571`, follow-up build job **`J4579`**
- **Package reviewed:**
  - `02_Video-Projects/064_Every-Planet-Explained-In-10-Minutes/10_Shorts/short02_venus_vs_uranus/07_Upload-Package/PACKAGE_MANIFEST.json` (`sha256=da6dbb031b2d44e43ce2d62f62096a1a0c5f526bd6fd077e8510852327c3f4fb`)
  - `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/064_Every-Planet-Explained-In-10-Minutes/10_Shorts/short02_venus_vs_uranus/06_Final-Exports/064_short02_venus_vs_uranus_v01_cover.jpg` (`sha256=b9e390f15630ff52bef83a281d73b0d164f0573e1398b5a0e4e7f778a6c7af42`)
  - `02_Video-Projects/064_Every-Planet-Explained-In-10-Minutes/10_Shorts/short02_venus_vs_uranus/064_short02_venus_vs_uranus_script_v03.md`
  - `02_Video-Projects/064_Every-Planet-Explained-In-10-Minutes/10_Shorts/short02_venus_vs_uranus/064_short02_QUOTECHECK_v02.md`
- **Critiques weighed & Chief weighting rule (`codex` reopen note, `2026-12-03T14:46Z`):**
  - **Perspective 1 — Codex (`codex.md`, `J4569`, commit `17103043a5`):** `sha256=16931afae597277fabafde0a965a923ec5c1f3fc7daa72f3f0b2750819218311`
  - **Perspective 2 — Gemini (combined 1 model perspective across both Gemini-authored slots, per Chief instruction):**
    - `gemini.md` (`J4570`, commit `5d5d36425d`): `sha256=c504dc4dc745b8b453ac833c591e0345d9e9dc85a5392bd4a442f13427333037`
    - `cursor.md` (`J4571`, commit `a219f56a17`, Gemini covering `cursor` slot): `sha256=73b9ec3aff08f35bef156ec006d4bac8ed61989d115bb6d5d2a43c771f3575f5`
  - **Consensus rule:** The two Gemini-authored critiques count as **one model perspective**, giving **two independent model perspectives** (`Codex` and `Gemini`). Changes are adopted where **both independent model perspectives agree (`2 of 2`)**, or where an explicit house rule / Chief constraint applies. Minority (`1 of 2`) proposals are logged for the record and not applied to `v01`.
- **Direct visual inspection (`macbook-2`):** Inspected `064_short02_venus_vs_uranus_v01_cover.jpg`, `064_short02_venus_vs_uranus_v01_cover_preview.jpg`, `064_short02_venus_vs_uranus_v01_review_8shots.jpg`, and parent long `064_thumb_B_venus_uranus_v02.jpg`. Confirmed directly:
  1. `v01_cover.jpg` reuses the golden Parker Solar Probe Venus source from Frame 0 (`01 R01` / `08 R08_loop`), with Uranus absent visually and verbally.
  2. Its 4-token overlay (`464°C VENUS / VS −224°C?`) duplicates `464°C`, `VENUS`, `−224°C`, and `?` verbatim from the listing title and sits over Venus's bright centre.
  3. The truncated Parker Solar Probe magnetometer boom protruding from the right edge collides directly with the `?` of `−224°C?` at both full resolution and phone preview size.

---

## Summary Table Across the Two Independent Model Perspectives

| Field | Codex (`codex.md`, Perspective 1) | Gemini (`gemini.md` / `cursor.md`, Perspective 2) | Consensus & Decision |
|---|---|---|---|
| **1. Title**<br>`Why Is Venus 464°C While Uranus Drops to −224°C?` (`48` chars) | **8/10 — KEEP** (concrete contrast, both planets named, preserve Ben-approved title) | **6/10 & 5/10 — Change** (weak curiosity gap, raw Celsius search phrasing; both note Ben-approved title stays unless re-cleared) | **KEEP** (`1 of 2` only + hard constraint: Ben-approved `OWB-J3904` title & Chief reopen lock). |
| **2. Custom cover (`v01_cover.jpg`)** | **7/10 — CHANGE** (4 tokens, repeats title temperatures, omits Uranus name, text over subject centre; rewrite to **`HEAT TRAP`**) | **5/10 & 5/10 — CHANGE** (repeats title, omits Uranus visually/verbally, right-edge probe boom touches `?`, repeats Frame 0 plate; split Venus/Uranus + non-repeating copy) | **CHANGE (`2 of 2` unanimous + Chief reopen lock + `THUMBNAIL_AND_TITLE_RULES.md` §2.3 & §4.3).** Build `064_short02_venus_vs_uranus_v02_cover.jpg` (leaving `v01` untouched) in Codex `thumb` job **`J4579`**: paired amber Venus (clean of right-edge probe boom) + icy cyan Uranus with **`HEAT TRAP`** (`HEAT` `#FFE000`, `TRAP` `#FFFFFF`) inside the 16:9 centre-safe band. |
| **3. Title + thumbnail together** | **6/10 — CHANGE** (both sell the same two temperatures; pair approved title with `HEAT TRAP`) | **3/10 & 3/10 — CHANGE** (verbatim duplication of `464°C`, `VENUS`, `−224°C`, `?`; drops Uranus) | **CHANGE (`2 of 2` unanimous).** Resolved by keeping the Ben-approved title and shipping the `v02` **`HEAT TRAP`** cover (zero repeated words or numbers). |
| **Thumbnail Test & Compare B / `THUMB_LEDGER.json`** | n/a | n/a | **None.** YouTube Shorts do not support Test & Compare (same precedent as `owb-geminids-short-j4015/DECISION.md`). No `THUMB_LEDGER.json` row; single `v02` custom cover set in `PACKAGE_MANIFEST.json` (and verified in Studio UI per `AGENTS.md`). |
| **4. Short hook / script `v03` & `v01.mp4` cut** | **8/10 — KEEP** (immediately clarifies Venus's surface vs Uranus's air; keep approved spoken words) | **6/10 & 4/10 — Change** (slow numeric opener, double possessives, only Venus gets causal "why", no loop; both note do not recut Ben-approved `v01`) | **KEEP** (`1 of 2` only + hard constraint: Ben-approved `v01.mp4` `4eb7d943…`, `gate_shorts_open` PASS `18.375 s`, Chief reopen lock). Forward lesson logged below. |
| **5. Description opening & chapters** | **6/10 — CHANGE** (Line 1 markets only parent long; Para 2 spoils mechanism; chapters N/A) | **6/10 & 6/10 — CHANGE** (Line 1 lacks Short search keywords & duplicates CTA; Para 2 spoils full Short; chapters N/A; Sources/Credits/Disclosure solid) | **CHANGE (`2 of 2` unanimous).** Zero-cost `PACKAGE_MANIFEST.json` rewrite: lead Line 1 with Short search terms while **keeping exact parent long title & `https://youtu.be/7WOH8YGkPgU` on Line 1** (per `J4102` delivery brief & Chief reopen lock); make Para 2 spoiler-free and source-verified; keep chapters omitted and `Sources:`, `Image credits:`, `Pictures:/Facts:` verbatim. |
| **6. Tags, schedule, Related video, captions, `social` block** | Keep (`2 Jan 2027 11:30Z` preserved) | Keep (`2 Jan 2027 11:30Z`, parent `7WOH8YGkPgU`, captions preserved) | **KEEP** unchanged (`social.coverMs: 0` & `social.alt` remain factually accurate for unchanged Frame 0 of `v01.mp4`). |

---

## Detailed Decisions (`keep` / `change`) With Exact New Text

### 1. Title — **KEEP**
```text
Why Is Venus 464°C While Uranus Drops to −224°C?
```
- `48` characters; Ben-approved (`OWB-J3904`); single Shorts Keeper question; `Codex` scores `8/10` (`KEEP`). Preserved verbatim per `J4572` brief and Chief reopen note.

### 2. Custom Cover (`064_short02_venus_vs_uranus_v01_cover.jpg` → new `v02` via Codex `thumb` job **`J4579`**) — **CHANGE**

- **Why (`2 of 2` agree + Chief reopen lock + house rules):**
  1. Both independent model perspectives name replacing the repeated `464°C VENUS / VS −224°C?` cover copy as **the single change that would most raise CTR**, and Chief (`codex`) explicitly directed `J4572` to resolve repeated cover copy under Shorts rules.
  2. `v01_cover.jpg` violates `THUMBNAIL_AND_TITLE_RULES.md` §2.3 & §5 (*"The thumb adds to the title. It never repeats it"*), uses 4 tokens, omits Uranus, reuses Frame 0's Venus source (§4.3 prefers a different picture from Frame 0), and has a cropped Parker Solar Probe boom colliding with `?` on the right edge.
  3. **Why **`HEAT TRAP`** over Gemini's `688°C GAP` / `688°C APART`:**
     - `HEAT TRAP` (Codex's exact rewrite) is **2 everyday words (9 characters)** with zero `°C` symbol clutter at 168 px, zero word/number overlap with the title, and adds the **mechanism/stakes** while the title states the temperature contrast.
     - It is 100% backed by locked VO Line 3 (`"traps heat in a runaway greenhouse"`) without spoiling `"carbon dioxide"` or `"runaway greenhouse"`, whereas `688°C` is never spoken in the Short and is a rounded derived figure (`464 − (−224.2) = 688.2 °C`), not a verbatim NASA figure.
     - It also avoids echoing the parent long's `464°C | -224°C` numeric cover (`064_thumb_B_venus_uranus_v02.jpg`).
  4. **Why paired Venus + Uranus art (incorporating Gemini's visual-contrast fix cleanly):**
     - Pairing the Short's own cleared glowing golden-amber Venus limb (cropped clean of the right-edge spacecraft boom) with its cleared icy cyan-blue Uranus plate creates immediate hot-vs-cold visual contrast at 168×94, shows **both** planets named in the title, gives search/Related viewers a genuinely distinct picture from Frame 0 (§4.3), and uses only already-cleared, already-credited assets in `064_short02_venus_vs_uranus_v01_pool.json` (`£0` spend, zero changes to `Image credits:`).

- **Exact `v02` cover specification (built by **`J4579`**; leave `v01_cover.jpg` untouched):**
  - **Output file:** `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/064_Every-Planet-Explained-In-10-Minutes/10_Shorts/short02_venus_vs_uranus/06_Final-Exports/064_short02_venus_vs_uranus_v02_cover.jpg` (`1080×1920` JPEG, plus `064_short02_venus_vs_uranus_v02_cover_preview.jpg`).
  - **Exact copy:** **`HEAT TRAP`** — `HEAT` in yellow `#FFE000`, `TRAP` in white `#FFFFFF`, heavy black stroke, house bold sans uppercase, spanning ≥ 60% of frame width cleanly inside the 16:9 centre-safe band (`y ≈ 653–1267 px` on `1080×1920`), over a dark-space band/seam (not over bright Venus centre), clear of the bottom-right duration corner.
  - **Verified cleared sources (already on NAS & credited in manifest):**
    - Venus: `/Volumes/data/mac-mini-archive/2026-10-24/YouTube/orbit-with-ben/02_Video-Projects/023_What-Happened-To-Venus/07_Edit-Project/nasa_pool_v01/harvest_v04/svs14095_14095_ParkerVenus_YouTube_NoText_NoMusic.mp4` (cropped strictly clean of the right-edge spacecraft boom).
    - Uranus: `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/033_Why-This-Planet-Has-21-Year-Winters/03_Reference-Material/harvest_J2299_v01/svs20390_Shot8_4k.mp4` (or `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/033_Why-This-Planet-Has-21-Year-Winters/03_Reference-Material/harvest_J2299_v01/weic2332a_hires.jpg` / `PIA01488.jpg`).
    - Distinct composition from parent long `064_thumb_B_venus_uranus_v02.jpg`; both planets clearly recognizable inside the 16:9 centre crop; zero spacecraft booms; no Orbit.
  - **Gate:** `python3 00_Brand/Channel-Setup/tools/thumb_preview.py short <v02_cover.jpg> --out <v02_cover_preview.jpg> --score` must PASS (sat ≥ 100, near-black ≤ 30%, legible at 168 px portrait and 168×94 centre crop with zero clipping).

### 3. Short Cut, Spoken Words, Frame 0, and Captions — **KEEP**
- Keep `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/064_Every-Planet-Explained-In-10-Minutes/10_Shorts/short02_venus_vs_uranus/06_Final-Exports/064_short02_venus_vs_uranus_v01.mp4` (`masterSha256` `4eb7d94377a9e59b9319f7ccfd9ec96091f60dbebb034c2e9ed6d75a2c6c77ff`, `18.375 s`, `gate_shorts_open` PASS `0/19` and `0/37` padded) and `Captions/064_short02_venus_vs_uranus_v01_en-GB.srt` (`2197ea8ca1761cb23f5802779ec9ce659f5162815719db54d19300925e91d8d8`) completely untouched.

### 4. Description (`PACKAGE_MANIFEST.json`) — **CHANGE**

- **Why (`2 of 2` agree + Chief reopen constraint):**
  1. Both perspectives scored the description `6/10`: Line 1 carried zero Short-specific search keywords (`Venus`, `Uranus`, `464°C`, `−224°C`), and Paragraph 2 immediately spoiled the Short's full payoff (`no true surface`, `96.5% carbon dioxide`, `runaway greenhouse`).
  2. Per the `J4102` delivery brief and Chief `codex`'s reopen instruction (*"keep parent name/link on description first line per delivery brief"*), **Line 1 keeps both the Short search hook AND the exact parent long title + `https://youtu.be/7WOH8YGkPgU` link**.
  3. Paragraph 2 removes the upfront greenhouse/CO₂/`no true surface` spoiler and removes the duplicate unlinked CTA line while keeping exact source-backed facts verified verbatim in `064_short02_QUOTECHECK_v02.md` (`C4` `"hottest planet in our solar system"`, `C6`/`C7` `"−224.2 °C (49 K)"` and `"colder than Neptune in some places"`), preserving the Venus surface vs Uranus air distinction.
  4. Chapters remain omitted (N/A on an `18.375 s` Short); `Sources:`, `Image credits:`, and `Pictures:/Facts:` remain verbatim from PR `#1671`.

- **Exact new `description` text for `PACKAGE_MANIFEST.json`:**
```text
Why is Venus 464°C while Uranus drops to −224°C? Full tour: Every Planet Explained in 12 Minutes (Mercury to Neptune) — https://youtu.be/7WOH8YGkPgU

Compare the hottest planet in our solar system with an ice giant whose coldest air drops to −224.2 °C (49 K) — colder than Neptune in some places — and see what drives Venus's scorching surface in real NASA and ESA imagery.

Sources: Williams, D. R. (2024), NASA Goddard NSSDCA Venus Fact Sheet — 737 K (464 °C) mean surface temperature and 96.5% CO2 near-surface atmosphere (https://nssdc.gsfc.nasa.gov/planetary/factsheet/venusfact.html) · NASA Science, Venus Facts — thick carbon dioxide atmosphere traps heat in a runaway greenhouse effect (https://science.nasa.gov/venus/venus-facts/) · NASA Science, Uranus Facts — no true surface; 49 K (−224.2 °C) minimum atmospheric temperature, colder than Neptune in some places (https://science.nasa.gov/uranus/facts/).

Image credits: NASA's Scientific Visualization Studio / Johns Hopkins APL / Naval Research Laboratory (Parker Solar Probe Venus flyby visualization & WISPR/Magellan 3rd flyby, SVS 14095); NASA Solar Dynamics Observatory (AIA 171 Å Venus transit); NASA Goddard Space Flight Center Scientific Visualization Studio (SVS 20390 Shot 8 Uranus); ESA/Webb, NASA, CSA, STScI (JWST NIRCam Uranus rings and polar cap, weic2332a, CC BY 4.0, https://creativecommons.org/licenses/by/4.0/); NASA/JPL-Caltech (Voyager 2 Uranus PIA01488; Magellan synthetic aperture radar Venus surface PIA00215).

Pictures: Real NASA and ESA space imagery and official NASA Goddard Scientific Visualization Studio planetary visualizations, cropped, colour-graded and animated with smooth camera moves, paired with AI-assisted voice. Facts: every number is checked against the sources listed above.
```

### 5. Tags, Schedule, Related Video, and `social` Block — **KEEP**
- **Tags:** Keep existing 9 tags verbatim (`venus`, `uranus`, `every planet explained`, `solar system planets`, `hottest planet in the solar system`, `coldest planet in the solar system`, `venus greenhouse effect`, `real nasa footage`, `space documentary`).
- **Schedule & Parent:** Keep `schedule: "2027-01-02T11:30:00.000Z"` (`J4285` Chief ruling), `relatedVideoId: "7WOH8YGkPgU"`, `parentLongPublishAt: "2026-12-16T18:00:00Z"`.
- **Social copy:** Keep `social.hook`, `social.question`, `social.alt`, and `social.coverMs: 0` unchanged (at `coverMs: 0`, the Buffer video cover is Frame 0 of unchanged `v01.mp4`, which still shows the Parker Solar Probe Venus flyby and `464°C VENUS VS −224°C?` frame-0 hook caption).

---

## Not Adopted (Minority / Out of `v01` Scope), for the Record

- **Title rewrites** (`Why Is Venus 464°C While Uranus Has No Surface at −224°C?`, `Why Is Venus Hottest While Uranus Is Coldest?`): `1 of 2` perspective only, and Ben's approved `v01` title (`OWB-J3904`) is locked unless Chief/Ben reopens it.
- **Script/VO rewrites** (cutting double possessives, inserting `"colder than Neptune in places"` into spoken Line 2, adding a spoken loop bridge): `1 of 2` perspective only, and `v01.mp4` is Ben-approved (`OWB-J3904`).
  - *Forward craft note for future Shorts:* Both models observed that `"Why Is X ... While Y ...?"` sets up a two-part causal promise while the script only explains Venus's cause and merely clarifies Uranus's measurement. Future comparison Shorts should either explain both halves or frame the question directly around the paradox answered on screen.
- **Cover text `688°C GAP` / `688°C APART`:** Rejected in favour of `HEAT TRAP` (avoids unspoken derived `688` vs `688.2`, avoids `°C` glyph clutter, adds mechanism rather than another temperature figure, and stays distinct from parent long `064_thumb_B_venus_uranus_v02.jpg`).

---

## Implementation Dependency & `J4102` Reopen Sequence

- **Queued build/package job:** **`J4579`** (`--kind thumb`, `--needs mini`, `--film 064`, `--stage upload`, `--after J4572`, `£0` spend, Codex primary `gpt-6-astra`) — waits for Chief merge/PASS of this `DECISION.md` PR, builds `064_short02_venus_vs_uranus_v02_cover.jpg` beside untouched `v01`, updates `PACKAGE_MANIFEST.json` (`thumbnail`, `thumbnailSha256`, and `description`), runs `thumb_preview.py short --score`, `gate_shorts_open.py`, and `youtube:package --dry-run`, and opens a PR to `main`.
- **No Studio job now and no `THUMB_LEDGER.json` row** (Shorts cannot run Test & Compare; `J4102` uploads the finalized package and verifies the custom cover + Related video `7WOH8YGkPgU` on the Mini).
- **`J4102` remains blocked pending Chief disposition (not reopened by worker `macbook-2`):** per Chief `codex`'s reopen note (*"Record DECISION.md and any implementation dependency before requesting J4102 reopen; no upload in J4572"*):
  1. Elected Chief reviews and merges this `macbook/J4572` PR (Chief PASS on `DECISION.md`).
  2. **`J4579`** builds `v02_cover.jpg` + updated `PACKAGE_MANIFEST.json`, passes all dry-run/gate checks, and opens its PR.
  3. Elected Chief merges `J4579`'s PR and **reopens `J4102`** referencing `05_Analytics/tests/panels/owb-064-short02-venus-uranus/DECISION.md` (`J4572`) and the merged `J4579` package commit so `J4102` uploads approved `v01.mp4` (`4eb7d943…`) Private in its reserved `2027-01-02T11:30:00Z` slot with the `v02` cover and updated description.
  - *(If Chief elects to ship `v01` as-is without the `v02` cover build, Chief may cancel `J4579` and reopen `J4102` directly from this `DECISION.md`.)*
