# Packaging critique — HOS 013 Darwin v02 Upload Package

**Date:** 2026-12-22  
**Critic:** Gemini (`gemini`, independent packaging panel for J6721)  
**Target files inspected:**
- `J6719_review_r2/PACKAGE_MANIFEST.json`
- `J6719_review_r2/Descriptions/darwin_long_description_v02.txt`
- `J6719_review_r2/Tags/darwin_long_tags_v02.txt`
- `08_Thumbnails/Selected/hos_013_thumb_A_break_the_seal_v02.jpg` (checked full-size and at 168×94 via `thumb_preview.py`; manifest Arm B `hos_013_thumb_C_dont_open_it_v02.jpg` also checked at 168×94 for click comparison)

---

## Scores

### 1. Title — **8/10**
**Current:** `Evolution: The Letter That Forced Darwin to Publish` (51 chars)
- Strong curiosity gap (`The Letter That Forced ... to Publish`), clear famous subject (`Evolution`, `Darwin`), leads with the primary neighbour term (`evolution`) at word 1, fits safely under 60 characters on mobile, and promises nothing the film cannot pay off.
- Weak spot: the `Evolution:` colon prefix reads slightly textbook/stiff compared with a natural search query (`how did Darwin discover evolution`), and `Publish` is slightly drier than the 20-year secrecy stakes. Still strong enough to keep as the locked launch title.

### 2. Thumbnail at phone size (168×94) — **7/10**
**Current (Arm A):** `hos_013_thumb_A_break_the_seal_v02.jpg` (`BREAK THE SEAL?`)
- What holds up at 168×94: one unmistakable hero silhouette (giant cream envelope + crimson wax seal), high contrast against dark shelves, crisp 3-word serif lettering completely clear of the envelope in the upper-left band, and nothing important under the bottom-right duration badge (just the magnifying-glass rim and dark desk corner).
- What drags CTR down:
  1. **`BREAK THE SEAL?` is soft, generic hook copy** and slightly off-story. Darwin did not hesitate to open Wallace's letter; the real tension is that he hid his own theory for 20 years and risked losing credit. Asking `BREAK THE SEAL?` reads like an escape-room prompt rather than high-stakes science drama.
  2. **Zero biology/evolution cue at 168×94.** The red wax seal is completely blank, the globe is cropped off the right edge, and the magnifying glass is tiny in the timestamp corner. Without the title, this looks like a generic fantasy/mystery envelope.
  3. **Low emotional stakes.** At phone size the Explorer is tiny and only mildly surprised, and the bright window + warm candles make the scene feel cosy rather than urgent.
- *(Comparison note on manifest Arm B, `hos_013_thumb_C_dont_open_it_v02.jpg` at 168×94: weaker than Arm A — splits focus between a low-contrast brass padlock on a dark drawer and a flat ribbon-tied stack on the desk, and `DON'T OPEN IT` uses a vague pronoun `IT` that breaks visual alignment with "The Letter" in the title.)*
- **Concrete rewrite:** Keep the Arm A giant wax-sealed envelope, Explorer, and upper-left serif layout, and replace `BREAK THE SEAL?` with **`HIDDEN 20 YEARS`** (cream `HIDDEN`, gold `20 YEARS` — 3 words, zero title overlap, factually exact, supplies the missing secrecy stakes). If the art is ever reminted, add a clear biological cue (e.g., an inked branching tree or finch beak sketch beside the magnifying glass / embossed on the seal).

### 3. Title + thumbnail together — **7/10**
- Zero repeated words between `Evolution: The Letter That Forced Darwin to Publish` and `BREAK THE SEAL?`, and the giant envelope directly visualises `The Letter`.
- Weak spot: the two text lines only spend one hook twice in different words — the title says a letter forced him, and the thumbnail says "break the seal?" — leaving the second curiosity lever (a **20-year secret** / a **rival reaching the same answer**) completely unused on the card.
- **Concrete rewrite:** Pair the locked title **`Evolution: The Letter That Forced Darwin to Publish`** with thumbnail text **`HIDDEN 20 YEARS`** so the thumbnail carries the 20-year secrecy hook and the title carries the forcing letter.

### 4. First 30 seconds / Short hook — **N/A (not supplied in brief; 7/10 on locked `darwin_script_master_v02.md` text only)**
- No video cut or script was supplied in the panel brief, and no moving video or audio was reviewed in this session.
- Checking the locked script text (`01_Script/darwin_script_master_v02.md`, lines 1–25) for packaging alignment only: 0:00 opens cleanly on Darwin's 20-year locked-drawer question and 0:21 establishes real career-ruin stakes, **but** 0:08–0:18 burns ~10 seconds on a textbook meta-promise (*"By the end of this film, you'll know how a few unlabelled birds, eight years of barnacles, and one letter..."*) and delays Wallace's letter until 0:52.
- **Concrete rewrite** *(VO is locked on 013; logged as a script-opening lesson for future longs, not a 013 retake)*: Replace lines 0:08–0:18 with: *"In June 1858, a letter arrived from the other side of the world—and inside was Darwin's own theory, written by someone else."*

### 5. Description first line and chapters — **7/10**
**Current opener:** `In June 1858, a letter arrived at Charles Darwin's home from Alfred Russel Wallace. Wallace had independently reached the same idea about evolution by natural selection, suddenly putting about twenty years of Darwin's private work, and the question of who would get the credit, on the line.`
- What holds up: follows the 11 Dec HOS template in exact order (scene-first opener, two live HOS Watch Next links, story-beat chapters, comment question, 6 primary-source lines, clean public-domain credit summary, honest AI/facts disclosure, 3 hashtags); chapter timestamps (`0:00, 1:15, 2:50, 4:33, 6:03, 7:27`) accurately floor the `cut_v02` part starts (`0, 75.12, 170.92, 273.52, 363.16, 447.66 s`).
- What needs fixing:
  1. **Search terms sit past the snippet cutoff:** `evolution` starts at character 139 and `natural selection` at character 152 — right at or beyond YouTube's ~125–150-character search preview truncation.
  2. **Mild spoiler + wordy second sentence:** Revealing *"independently reached the same idea"* in line 1–2 answers half of the letter mystery before the click, and *"suddenly putting about twenty years of Darwin's private work, and the question of who would get the credit, on the line"* is hedged (`about`) and comma-heavy.
  3. **Two weak chapter labels:** `1:15 Darwin's Galápagos finches (unlabelled by island)` reads like a spreadsheet parenthetical rather than a story beat; `2:50 The engine and the barnacles` hides the searchable concept (`natural selection`) behind a vague metaphor (`The engine`).
  4. **Minor package hygiene (not blocking, worth cleaning in the same pass):** `PACKAGE_MANIFEST.json`'s `note` field still contains stale VO-only chapter times (`2:51, 4:36, 6:06, 7:28`) alongside the corrected `cut_v02` times; `pinnedCommentFile` and `playlistId` are `null` (ensure the pinned comment repeats the description question verbatim when set); `darwin_long_tags_v02.txt` uses only 8 tags (~140/500 chars) and could add natural search queries like `darwin and wallace` and `how did darwin discover evolution`.
- **Concrete rewrite (opener + chapters):**
  - **Opener:**
    > In June 1858, a letter about evolution by natural selection arrived at Charles Darwin's home from Alfred Russel Wallace. Twenty years of Darwin's private notebooks—and the credit for explaining how life changes—were suddenly on the line.
  - **Chapters:**
    ```text
    0:00 The twenty-year secret
    1:15 Darwin's unlabelled Galápagos finches
    2:50 Natural selection and eight years of barnacles
    4:33 Wallace's fever letter
    6:03 The night nobody noticed
    7:27 The missing piece
    ```

---

## Closing verdict

- **Which would you click, and why?** Between the two manifest arms (A `BREAK THE SEAL?` vs C `DON'T OPEN IT`), I would click **Thumb A (`BREAK THE SEAL?`)** because its giant wax-sealed envelope pops unmistakably at phone size and visually matches "The Letter" in the title, whereas Thumb C splits focus between a dark padlock and a flat manuscript stack under a vague `IT` teaser.
- **The single change that would most raise CTR.** Replace `BREAK THE SEAL?` on Thumb A with **`HIDDEN 20 YEARS`** so the crisp wax-sealed letter stays intact while the card adds the missing 20-year secrecy stakes instead of repeating "open a letter."
