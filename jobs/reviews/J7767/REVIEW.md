# J7767 — Independent Verification of Repaired Cut `v03` and Carried-Over Film Score: WW2 033 P-40 Warhawk

- **Reviewer:** Gemini (`gemini`, Mac mini), independent of `v03` builder (`codex`, J7702 repair, WW2 PR #876 merged on top of J7701 WW2 PR #856). Worker review only — no PASS, no merge, no upload, no schedule date.
- **Asset checked:** `/Volumes/data/studio-live/ww2/02_Video-Projects/033_P-40-Desert-Fighter/07_Edit/J7701/first_cut_v03/p40_first_cut_v03.mp4`
- **Verified SHA-256:** `eafac44f4fd11648725d3e41be7fd49a51d6893f5742237e14058d7a01d34221` (103,008,904 bytes; 1920×1080 H.264 25 fps, 23,914 frames, 956.560 s video / 956.544 s AAC stereo audio / 954.488 s `mov_text` captions).
- **Compared baseline (`v02`, checked by eye and ear in J7702):** `p40_first_cut_v02.mp4`, SHA-256 `488a4d7f79eed19cbb4a5012ef23fac9f8afa0d788edd5cf81d01890445024dd` (103,014,384 bytes).
- **Scope & limits:** Bounded diff verification per J7767 brief — direct visual inspection of extracted PNG stills for both repaired drawings (`p044` and `p086`, start/mid/end + following transitions `p045`/`p087`) plus full independent tool checks (SHA-256, packet-level stream parity across `v:0`/`a:0`/`s:0`, `-xerror` decode, `sfx_kit.py mix` loudness, and subtitle comparison). No new audio listening or moving-video review claimed in this session; all audio, captions, and 145/147 video pieces are bit-for-bit identical to `v02`.
- **Cost:** GBP 0.

## Result: **VERIFIED — SCORE CARRIED OVER TO `v03` (`10/10 ready`), STAGED ON BEN'S WATCH, PARKED FOR CHIEF MERGE**

| Check | Result | Independent Evidence |
|---|---|---|
| Repaired drawing 1: `p044` (`s034 D3`, 4:13.04–4:24.44, checked at 4:13.2, 4:16.0, 4:24.2 + next shot 4:25.0) | **PASS** | Orphaned diagonal arrow stub from `v02` completely gone; Box 1 (`16 Sep 1943 / Maj. Gen. House / Letter`) border crisp and intact on clean beige parchment; `diagram_stages_v01.py` `D3_1 = [(754, 300, 2560, 1440)]` |
| Repaired drawing 2: `p086` (`s069 D4`, 9:11.84–9:16.72, checked at 9:12.0, 9:13.5, 9:16.5 + next stage `p087` at 9:17.2) | **PASS** | Horizontal arrow stub and sliced caption (`"Reply awaited from Eisenhower's h"`) from `v02` completely gone; `Operations Division` folder border crisp and intact; full 3-folder diagram and complete `"Reply awaited from Eisenhower's headquarters"` caption appear cleanly at `p087` (9:17.2); `SCHEM[69][0]` mask `[(805, 300, 2560, 1440), (130, 1220, 1200, 1320)]` |
| Video stream parity vs `v02` (`ffprobe -show_packets -show_data_hash sha256`) | **PASS** | `23,914` packets exact (`same_len=True`, `ts_diff=0`); only `7` packets differ (`[6326, 6327, 6576, 6577, 13796, 13797, 13801]`), all strictly inside `p044` `[6326, 6611)` and `p086` `[13796, 13918)`; `0` diffs outside approved ranges (`23,907/23,914` video packets and all 145/147 other pieces bit-for-bit identical) |
| Audio stream parity vs `v02` (`a:0`) | **PASS** | `44,839 / 44,839` AAC packets bit-for-bit identical (`ts_diff=0`, `hash_diff=0`) |
| Subtitle stream parity & external match (`s:0`) | **PASS** | `436 / 436` `mov_text` packets bit-for-bit identical (`ts_diff=0`, `hash_diff=0`); `218 / 218` extracted SRT cues match `v02` and external `captions_v01.srt` (`81d70f5c`, 20,648 bytes) identically |
| Full decode (`ffmpeg -v error -xerror -f null -`) | **PASS** | Exit code `0`, empty stderr |
| Loudness (`scripts/sfx_kit.py mix`) | **PASS** | `Mix level PASS: -15.5 LUFS, true peak -1.5 dBTP` |
| `G12` provenance note (J7702 item 4) | **PASS** | Verified in `ww2` commit `d8984e71` (`03_Picture/J7699_SEARCH_PROVENANCE_v03.md`: USAAF Author, Commons Source/HRA URL, P-39Q-1-BE `42-19447` subtype note, existing `Bell P-39 Airacobra` label retained) |

## Film Score & Watch Page Staging

- **Film score carried over in `05_Analytics/scorecard/film_scores.json` (`WW2:033`, `cut: v03`):** **10/10 ready** (no 0s, First Look PASS `0.0 s` seen / `0.0 s` written & `4.0 s` spoken, Loud Enough PASS `-15.5 LUFS`, packaging `4/4`, `fixes: []`).
- **iCloud staging for Ben's watch:** Copied to `WW2 UAT/033_P-40-Desert-Fighter/p40_first_cut_v03.mp4` and verified exact SHA-256 `eafac44f4fd11648725d3e41be7fd49a51d6893f5742237e14058d7a01d34221`.
- **Board watch registration:** `jobs.py awaits J7767 --card WW2:033 --airs "2027-01-23 17:00" --due "2027-01-10 20:00"`.
- **PR status for Chief merge:**
  - `orbit-with-ben` PR **#2524** (`gemini/J7702-ww2-033-film-score`): updated for `v03` (`eafac44f`) and rebased/merged cleanly with `main` — **OPEN, ready for Chief merge**.
  - `ww2` PR **#856** (`claudecode/J7701-p40-first-cut`) and PR **#876** (`codex/J7702-v03`): **already MERGED** on `ww2` `main`.
