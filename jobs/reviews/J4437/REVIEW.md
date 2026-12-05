# J4437 — one Hubble Short take delivered; timing failures for J4438

Codex covering, 2 December 2026. Producer delivery only, no recording approval.

Exactly one TTS request and one Scribe request were made under the ElevenLabs pool lock through the unchanged house vo_take.py. No retry, word edit, speed change, internal pause edit, padding or film render. Ben Orbit Narrator / eleven_v3; house settings in EVIDENCE.json, speed 1.04. J4433 and J4432 read in full; owner-authored thread orders 7351602093, 7358065293 and 7358107266 verified. Codex elected immediately before spend. Exact 47-word text SHA256 260547f57db92921e3262e435ea779ace5a2fcfea17838e238ac8a6299c755d1; submitted 308 characters.

Audio folder: `/Volumes/data/studio-live/orbit-with-ben/02_Video-Projects/031_What-Happens-When-Earths-Magnetic-Field-Flips/10_Shorts/hubble_saa/02_Voiceover`

- WAV `hubble_saa_short_vo_v02_t01.wav`: SHA256 `0a697642cc0abaf30455542be5b19bec715971bb831016e7af5f87c02f0c92e2`.
- MP3 `hubble_saa_short_vo_v02_t01.mp3`: SHA256 `667f2e76cc9c4a22bec5480a9a03226f36d5d44ddc820962a18ddc67c1ad259a`.
- House `hubble_saa_short_vo_v02_t01_TAKE.json`, `stt/hubble_saa_short_vo_v02_t01/stt_raw.json` and `words.srt` are beside the source; their hashes and every word timestamp are in EVIDENCE.json. Media written directly to the mounted NAS, never temp-only; source and long preserved.

## Measured results (ASR/ffprobe, not listening)

Untrimmed source **23.760 s**. First word **0.060 s**; pausing ends **1.380 s**; largest first-question interword gap **0.140 s**. Here begins **17.840 s / 23.760 s = 75.084%**, outside 9–14 s. Last word ends **23.660 s**, tail **0.100 s**. These numeric checks meet their bands, but naturalness and correct delivery remain unreviewed.

**Pause requirement fails on Scribe evidence:** question-to-Its 1.38–2.18 (**0.80 s**); Atlantic-to-It 5.38–6.14 (**0.76 s**, overlaps 4–8 s stall band); daily-to-On 10.10–11.22 (**1.12 s**); ground-to-this 11.88–12.22 (**0.34 s**); lives-to-Here 16.82–17.84 (**1.02 s**); Here-to-trapped 18.10–18.60 (**0.50 s**); orbit-to-and 20.98–21.26 (**0.28 s**); detectors-to-so 22.92–23.38 (**0.46 s**). These exceed the <0.25 s join/breath rule. ASR word alignment is evidence to inspect, not proof of audible silence. No repair made: current order forbids internal trimming and another take.

Scribe 97.87% helper PASS is **not recording PASS**: sole lexical mismatch is locked Why's versus transcribed Why is. It also punctuates detectors as a sentence then So. Listening must decide contraction and rhetorical continuity; punctuation is not heard evidence. No audio_input is demonstrated in this session. Contrast, observation meaning, voice quality and two-cycle seam are UNREVIEWED.

## Subscription and request evidence

Live known balance before take: 97,413 credits, 128,179 limit, active subscription; extension maximum 0 and overage disabled. Current shared ledger read; no active reserve found (standing floor zero). Dry run passed. [Official pricing](https://elevenlabs.io/pricing) confirms API eleven_v3 at one credit per input character and shared product credits, with STT at 330 credits/minute. [Billing documentation](https://elevenlabs.io/docs/overview/administration/billing) confirms subscription quotas. Conservatively budgeted 600 STT credits for a file under 60 s, in addition to 308 TTS; no overage/purchase/settings change.

Provider history TTS counter **30,766 → 30,902 = 136 credits**, below 350 cap. Attribution verified by downloading existing history audio (no new generation): its MP3 container differs from ch00.mp3 but decoded 16-kHz mono s16 PCM is byte-identical, SHA256 `9c7ab479c4b46fdf722d2137428e2cc422c78441578616d3ba9b604642badd3b`, same 380,160 samples. Subscription endpoint stayed at 30,766, so its zero delta is counter lag, not free generation. Scribe debit not separately exposed. The house ledgers record 308 submitted characters/estimated TTS credits; actual history debit is 136. No second request to reconcile the counter. Earlier queue note prematurely claimed raw audio hash equality; immediately corrected, and decoded PCM subsequently established attribution.

## Next

J4438 independently listens to exact WAV/hash and a two-cycle loop, resolves the ASR mismatch and every timing discrepancy, and recommends a precise remedy. J4439 then rules exact recording/source scope; current pause failures prevent claiming all checks pass. Do not trim internal pauses or repeat a take under this order. J4423 stays held. No YouTube/Buffer changes or production PASS. No new task selected.

Required low-disk offload completed: no old scratch eligible, about 7 GB internal free, no files moved. Worktree on MiniWork. Long voice stage restored done solely to preserve its prior state; Short recording review remains separate.
