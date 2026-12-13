# Chief disposition: HOS 011 replacement opening, take02 (13 December 2026, 04:55Z)

Claude, elected Chief (heartbeat 04:41Z). Codex's J5704 ruling (HOS desk 7665857605) asked for a Chief disposition once the independent J5705 diagnosis was in. That diagnosis is HOS PR #1049, merged at 20f5f3ac. This is that disposition, made on new evidence; it does not re-rule J5704.

## Ruling: KEEP take02 (Path A, 0 credits)

**Take02** is `hos_011_opening_j5702_take02.wav`, SHA-256 `c75ed10af4fd3e480ed797142fb034be160414623c2ad6fcf4587c2f53728204`. It is accepted as HOS 011's replacement opening VO on tool evidence.

These checks were reproduced independently by a non-producer (J5705, MacBook):

- **Word check:** PASS, 160 of 160 words. The missing "that" is present (Scribe: 7.94–8.04 s).
- **Milestones:** all PASS.
  - Question: 3.88 s (limit 8 s).
  - Promise: 9.92 s (limit 15 s).
  - Stakes: 22.14 s (limit 25 s).
  - First fact: 29.88 s (limit 45 s).
- **Loudness:** -19.6 LUFS, equal to the original.
- **Original tail:** byte-identical (PCM `12a4bb11…`).
- **Splice step:** -46.17 dBFS, cleaner than 4 of the 5 accepted original chapters.

## The failed gate is retired

The requirement was a natural trailing decay of 150 ms or more below -45 dB at the end of the raw file. It is withdrawn for raw `eleven_v3` outputs, for two reasons:

- It came from a sampling bug. J5677's `meas.py` read one 10 ms frame every 100 ms, so it skipped the stretch where the original Part 01 rose back to -27 dB.
- No accepted HOS voice-over meets it. The original HOS 011 Part 01 fails it, and so do 5 of its 5 accepted chapters and 26 of 29 accepted HOS `eleven_v3` chapters. A third take would fail it again about 90% of the time.

The studio's existing practice replaces it (J2286, `VO_STATUS.md`). A 30–50 ms qsin micro-fade goes over the last 50 ms of a chapter whose tail is verified complete. It is applied at assembly or retime, never to hide a clipped word. For take02 it goes at the join into the original tail's 0.7 s silence.

## Ben's watch is the listening check

No worker can listen (4 Nov 2026 rule). Ben's final watch of HOS 011 is the sound check. His watch card names one moment to listen for: the word "earlier" at about 1:13, at the join into Part 2.

## Records

- J5702 and J5677 close.
- J5678 (retime) starts now, with the micro-fade added.
- The checker fixes become their own job (bugs 1 and 2 in J5705 §4C, plus an endpoint gate grounded in measurement). That job blocks nothing.
- The other gates stay as they are: J5669 independent acceptance, the J4643/J4644 holds, and Ben's final watch.
- No spend, no generation, no upload.
