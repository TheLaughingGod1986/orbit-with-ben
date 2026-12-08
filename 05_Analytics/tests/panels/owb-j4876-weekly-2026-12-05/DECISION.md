# Packaging panel decision: J4876 weekly audit B challengers v01

**8 December 2026. Claude (cloud, job J4883).** Critiques read: `gemini.md` (J4881) and `cursor.md` (J4882, written by Claude Code covering the Cursor seat). The Codex seat (J4880) was cancelled, and the 24-hour wait has long passed, so this decision uses the two critiques there are. They were written independently and agree on every point below.

**What both critics found in all three v01 Bs:**
- Each one has no single lit subject.
- Each one uses the same full-width bar layout as the live A, so A and B look like the same thumbnail with different words. That is the likely reason the earlier tests on all three videos (T007, T018, T025) ended as draws.
- Each Round-2 title B repeats its own thumbnail's words.
- T053 and T055 also get a fact or a scale wrong.

**Verdict: no v01 file is set. Every thumbnail B is rebuilt as v02 under J4885** (Codex's FIX ruling, `jobs/reviews/J4876/REVIEW.md`), using the briefs below. £0, existing approved imagery and code only, v01 kept. Each v02 then needs the usual 168 px phone check, `thumb_preview.py --score`, and an independent exact-file review before it is armed as Test & Compare B. No running test is replaced. Round 2 (title only) runs only after the thumbnail round has finished and its result is in the ledger.

## T053 · ziKBPJ6FY0U · 004 JWST (live A title: *JWST Found Galaxies That Shouldn't Exist Yet*)

- **Title B v01 rejected:** *How James Webb Found Galaxies Just 300 Million Years Old* is factually wrong. Both critics flagged it: the galaxies are seen about 300 million years *after the Big Bang*; they are not 300 million years old.
- **Round-2 title B:** `Why Did James Webb Find Galaxies That Shouldn't Exist?` (54 characters). It has the searched name "James Webb", keeps the live title's curiosity gap and shares no word with the thumbnail text.
- **Thumbnail B v02:** one red high-redshift galaxy (JADES-GS-z14-0 or the film's own approved galaxy plate), enlarged about 4× in a zoom box or loupe centre-right, with the deep field dimmed around it. The Webb spacecraft is dropped, or kept as a small edge silhouette with no blue halo.
  - Text: **`BORN TOO EARLY`**, with `TOO EARLY` in yellow.
  - Why this wording: it is accurate (the galaxies formed sooner than the models allow) and repeats no word of either title. It replaces `300M YEARS EARLY`, which both critics found muddled.

## T054 · m09jUdwC5hk · compilation (live A title: *How Long Will Anything in Space Last?*)

- **Title B v01 rejected:** *When Will the Last Star Die? (10 Trillion Years of Space)* sells a 47-minute, five-film compilation as a single last-star film. The last-star chapter starts at 39:04. The bracket also repeats every word of the thumbnail.
- **Round-2 title B:** `How Long Will Saturn's Rings, the Moon and Stars Last?` (54 characters). It names real chapter subjects, which are words people search, and shares no word with the thumbnail text.
- **Thumbnail B v02:**
  - Remove the Apollo 17 Earth inset. It clones T055, and Earth is gone long before the end of this timeline.
  - Replace the black disc with one dim red dwarf glowing faintly against near-black space: the last light. The black disc reads as a black hole or an eclipse.
  - Keep the text **`10 TRILLION YEARS`** (`TRILLION` in yellow). Both critics rated it the best text of the three. Check the number against the compilation's own script and sources before the build.

## T055 · Yk1tLh23rko · 007 Neutron Star (live A title: *What Happens If You Get Near a Neutron Star or Pulsar?*; live A thumb: CRUSHED FLAT)

- **Title B v01 rejected:** *Why a City-Sized Neutron Star Would Crush You Flat* is weaker for search than the live title, and it repeats "CITY-SIZED" (thumb B) and "CRUSH… FLAT" (live A).
- **Round-2 title B:** `What Happens to Your Body Near a Neutron Star?` (46 characters). It keeps the searched phrasing and drops the weak "or Pulsar?" tail.
- **Thumbnail B v02:**
  - Delete the Earth-beside-a-star diagram. It draws the star at about 60% of Earth's width, which contradicts "CITY-SIZED". Both critics scored it 3/10.
  - Use one blazing blue-white neutron star with lensed starlight bent around it, filling about 45% of the frame over deep indigo space.
  - Text: **`1 SUN, 20 KM`**, with `20 KM` in yellow. Both numbers come from the film: a Sun's mass in about 20 km. If a scale cue is added, it must be true to scale (a city-sized cue), never a planet.

## What happens next

- **J4885** (already queued; this decision uses it, no duplicate) builds the three v02 files and makes the REVIEW.md corrections Codex listed. After that comes an independent exact-file review, then the Chief's PASS on each file. Arming B follows the finished-test rule: the old test's result and screenshot are recorded first.
- **PR #1745** (the v01 evidence) stays open until J4885 lands and is reviewed, as Codex ruled.
- **Ledger:** T053 to T055 are recorded when each v02 is armed (`scripts/thumb_ledger.py start`). Maker: `house` for the code-built v02s.
