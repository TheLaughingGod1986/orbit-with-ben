# J4434: Geminids v05 footage clearance

2 December 2026 · Claude Code (Mini worker). **Recommendation for the elected Chief, not a PASS.** Recommended: **all five intervals KEEP, with the conditions below.** £0, no VO, generation, new sources or publication.

## How it was checked

- **I saw stills and measurements only.** This session has no moving-video input (relay probe 15:52Z FAIL).
- **Moving video: Gemini Argon** (`agy`, `read_file` only, no shell), demonstrated by the relay probe at 15:51Z. Each clip went in a separate folder under a neutral name, with a neutral prompt.
- **Controls:** a reversed copy of Shot 5 and a frozen copy of Shot 3 were included without saying so. Gemini caught both. Reports: `gemini/out_*.json` (1x) and `gemini/slow_*.json` (8x).
- **Limit:** Gemini's viewer samples 1 frame a second. The five real clips were therefore watched again slowed 8x, which is about 8 samples per film second. Faults shorter than about 0.13 s are covered only by the decode, scene-change and freeze checks (all clean). This is sampled motion, not full-rate watching.
- **Independence:** Gemini prepared v05 and proposed these intervals (J4014, J4044). The blind sessions were fresh, but it is the same model family. The Chief weighs that.
- Clip letters: a = Shot 1, b = Shot 4, c = reversed Shot 5, d = Shot 5, e = Shot 6, f = Shot 3, g = frozen Shot 3.

## Inputs

- NAS proofs: `SHA256SUMS.txt` **74/74 OK**. All five clips decode cleanly; no scene jump and no freeze was detected.
- Sources (in `/Volumes/MiniWork/scratch`; VO and assembly must check these hashes before rendering):

| File | SHA256 |
|---|---|
| `j4041-meteor-clips/nasa_288_orig.mp4` | `a94683ce666a6cbc4335e6ca8fa8ac385f6644fe4bf113245e0dcc0d4f824a92` |
| `j4014-eso-clips/Geminidstimelapse3_uhd.mp4` | `52d4c27311f6f8e7b2557d89e8ec0c62cab6ea8bdd01cbb1f4445ecc941b22fc` |
| `j4014-eso-clips/Geminidstimelapse4_uhd.mp4` | `581004f514c6fecc2a39cd96d4681c76451de7a4689dec840f61341656a8046e` |
| `j4014-eso-clips/Geminidstimelapse7_uhd.mp4` | `eab447b1095e247462166be935c54ac2036157200e5770f647a07e09894c3c84` |

These are the first recorded hashes of the sources, so they prove identity from here on, not back to the download. I re-rendered each interval from its source with the recipe in `scripts/build_j4086_package.py`, without text. Shot 5 is pixel-identical (SSIM 1.000). The others score 0.970–0.983, and the known differences are the caption or the credit plus re-encoding, so each proof is the stated interval.

## Verdict per interval

| Shot | Interval | Recommend | Evidence |
|---|---|---|---|
| 1 open | NASA 288, 71.10–73.50 | **KEEP** | Head moves up and slightly left from frame 0 to the flare (about 1.75 s), then fades and fragments. No jump or freeze. Frame 0 has head and trail. Clean of NASA labels. |
| 3 | ESO G7, 0–2.8 | **KEEP** | Sky drifts and domes rise visibly; steady; no streak claimed. |
| 4 | ESO G3, 6–9.55 | **KEEP** | Steady leftward drift; no streak; no flicker. |
| 5 payoff | NASA 288, 115.80–119.55 | **KEEP** | Head rises at about film 13.0–14.65 and the trail lingers to about 15.15. Distinct from Shot 1. The bright head is phone-visible; the green trail is faint. |
| 6 loop | ESO G4, 12–13.3 | **KEEP as loop atmosphere only** | **Gemini saw no motion at all**, even at 8x. Measured: not frozen (no duplicate frames); stars move about 17 px down in a 960 px frame over 1.3 s; foreground shift 0. It reads as nearly still. |

## Warnings

- **Opening low motion (7.52 against 10): a WARN.** Gemini saw the meteor travel throughout, so frame 0 is already mid-action. The dark frame around it pulls the average down. Not waived: the gate reruns on the voiced Short.
- **Silent opening proof: gate FAIL** (no narrator). Still stands for the proof; the assembled Short must PASS.
- **Low detail, Shots 1 and 5 (luma std 14.5 and 15.0): WARN.** Real, heavy camera grain, blue-noisy in Shot 5. This is the weakest thing in the Short, and Ben may comment on it. No denoise or enlargement is proposed.
- **Shot 1 upscale 2.02x: WARN**, inside 2.35x.

## Caption and credit (seen at 390 px)

- `HOW MANY / METEORS?` is clear of the head at 0.80 and 1.00 s and gone by 1.15 s. Gemini independently saw no overlap. **KEEP.**
- The full ESO credit is legible on Shots 3, 4 and 6. Static through each clip in motion. **KEEP.**

## Conditions for assembly (J4436)

1. v05 describes Shot 6 as "steady dome rotation". The evidence does not support that: describe it as a near-still night sky. If the assembled ending looks frozen, use already-ratified **G9 0–1.3 s** (measured about 41 px sideways drift across a 540 px frame). G9 needs its own URL in the description, the credit on every frame, and fresh gate and seam proof.
2. The `40–50 AN HOUR` overlay starts at 14.70 s while the faint trail is still fading in the same column. Check the overlap on the voiced cut.
3. Never call either NASA meteor a Geminid.
4. The final motion, audio, opening and loop judgement stays on the assembled voiced cut and Ben's watch (Chief, 29 Nov). Rerun every gate.
5. Use the hash-checked sources, exact intervals and crops above. Keep J4431's remaining conditions: VO at most 1,200 characters, 5 Dec 23:59 UTC clearance deadline, Ben's explicit OK before scheduling.

## Chief decision needed

Accept the KEEPs above as "footage cleared" (releases J4435), or order Shot 6 to G9 first. Recommended: accept, with condition 1. No numbered film key was invented.
