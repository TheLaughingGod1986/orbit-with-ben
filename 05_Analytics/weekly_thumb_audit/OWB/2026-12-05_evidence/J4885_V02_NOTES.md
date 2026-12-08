# J4885 v02 thumbnail rebuild notes (8 Dec 2026, Claude Code worker)

Built to `05_Analytics/tests/panels/owb-j4876-weekly-2026-12-05/DECISION.md` (J4883). v01 files untouched; v02 files are in each film's `08_Thumbnails/repackage_2026-12/J4885_v02/`. Hashes, scores and sources: `DESIGN_MANIFEST_v02.json`. Builder: `00_Brand/Channel-Setup/tools/build_weekly_thumbs_j4885_v02.py`. £0, no generation.

Layout: both critics said the v01s copied the live A full-width top bar. All three v02s use a stacked text block on the left and one lit subject right of centre.

| Test | Video | Text (yellow) | Subject | Removed | Score |
|---|---|---|---|---|---|
| T053 | ziKBPJ6FY0U | BORN **TOO EARLY** | NASA pull-out enlargement of JADES-GS-z14-0 in a white loupe; NASA label cropped off, white arrow painted out; deep field dimmed | Webb spacecraft and blue halo; "300M" copy | PASS sat 141.8, near-black 27.6% |
| T054 | m09jUdwC5hk | 10 **TRILLION** YEARS | one code-drawn dim red dwarf on dark maroon space | Apollo 17 Earth inset; black disc | PASS sat 161.3, near-black 7.9% |
| T055 | Yk1tLh23rko | 1 SUN, **20 KM** | own 007 master frame t=465 s sphere regraded blue-white, code-drawn lensed-starlight arcs, deep indigo | Earth-beside-star diagram; no scale cue added | PASS sat 134.5, near-black 7.2% |

Number sources:
- T055: `02_Video-Projects/007_What-Happens-To-Your-Body-Near-A-Neutron-Star/01_Script/neutron_star_script_master_v01.md` line 18: "typically about as massive as the Sun, squeezed into a ball only about twenty kilometres across".
- T054: `02_Video-Projects/005_The-Last-Star-In-The-Universe/10_Shorts/FRIDAY_LAST_STAR_SHORT.md` line 16/19: "The smallest of them can shine for about ten trillion years". The same text was approved on the 005 long B v02 (T016, `docs/review/J1759/DECISION.md`). **I did not find the compilation's own script in the checkout.** The reviewer should confirm the last-star chapter (starts 39:04) says ten trillion before PASS.
- T053: no number in the text.

For the reviewer:
- Live A on ziKBPJ6FY0U already reads "TOO EARLY?". The panel picked BORN TOO EARLY because it repeats no *title* word, but it does repeat two words of the live A *thumbnail*. That is the panel's call; I flag it rather than change it.
- The T054 red dwarf is drawn in code, not taken from a film frame. The panel asked for "near-black" space, but the near-black gate (≤30%) needs a lifted background, so the space is dark maroon.
- Phone sheet (168 px and 352 px beside live A) and the official `thumb_preview.py --score` sheet are in the 004 J4885_v02 folder; hashes are in the manifest.

Not done in this run (still open on J4885): the REVIEW.md audit corrections (76 vs 89, Shorts covers vs titles, UNKNOWN frame 0, estimate labels, style criteria, cohorts and image coding, screenshots and read times), the F-jImX5h7ws ledger record from a fresh read-only Studio read, the PR, and queuing the independent review.
