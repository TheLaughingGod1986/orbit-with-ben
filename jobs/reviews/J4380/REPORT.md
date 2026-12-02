# J4380 — bounded opening search and shelving recommendation

Producer: codex. 2 December 2026. **Recommend shelving this draft; independent decision belongs to J4381.** No new export or approval. J4374 remains held; PRs 1598 and 1600 remain unmerged. No upload, schedule, UAT, generation, VO or spend. Existing v01–v03 and manifests are unchanged. Air remains unset.

## Bounded candidate search

Inspected r04 first, followed by r15/16 and r05: three existing assets, within the 20-minute limit. Evidence under `/Volumes/MiniWork/scratch/J4380-evidence/`; exact source and still hashes are in EVIDENCE.json. These are still-frame observations, not a claim to perceive motion.

| Candidate | Evidence | Reason rejected for frame 0 |
|---|---|---|
| r04 shower shell | r04.jpg, source from 3.8 s at 1 fps; r04_crop.jpg at 4.5 s, crop 608×1080 at x=520 | Best subject match, but the two small textured bodies remain embedded in a dense Cartesian grid, concentric ticked rings and many dots. The portrait crop is full bleed at 1.78× and retains both bodies, yet reads as a diagram rather than a clear, striking stellar encounter. The ordinary centre crop loses useful separation; moving the crop does not resolve the visual clutter. This is an editorial rejection, not an asserted automated gate failure or a blanket ban on our own graphics. |
| r15/16 path | r15.jpg, full source at 0,2,…14 s | Grey horizontal trajectory band dominates; baked Coming closer/Sharper focus text adds another message, followed by unspoken 1/5 light-year. It is the same dense grid treatment. Cropping the label alone leaves the band and ambiguous bodies; no suitable finished opening selected. |
| r05 drift path sky | r05.jpg, full source at 0–5 s | Only one central body with a sky-direction arrow; no second star or Sun/visitor relationship. Our night sky label adds an unspoken message. Does not establish the requested encounter. |

No candidate passed the editorial preflight, so novelty against the last ten Shorts, final native-motion acceptance, repeat compliance and finished-cut gates are **not certified**. No fourth candidate search, generation or repeated render was attempted. The existing flare opening is still FIX, not an acceptable fallback. J4381 should decide shelving on this bounded evidence, rather than restart the unchanged search. This is a recommendation only; it does not shelve the film or alter its approved long or other Shorts.

## Actual v03 VO, independently reconstructed

Read the v03 assembler from d2d1d0f080 and source alignment `full_master_v03_pack/gliese_words_list.json`. Re-ran build_vo in memory from the existing source WAV. Quantized reconstruction matches the existing stem_vo.wav exactly (maximum sample difference 0), with 1,046,208 spoken samples at 48 kHz (21.796 s), followed by 48,000 samples / 1 s tail. This is alignment and PCM evidence only: no fresh ASR or listening.

VO_AUDIT.json records all 13 real source intervals, their mapped words, source boundary margins, caption timings and independently accumulated PCM positions. All 62 selected alignment tokens occur once, in order, with no timestamp crossing at any source boundary. Head margins are 20–40 ms; tail margins 20–60 ms. The 12 ms entrance fades end before the aligned first word; no aligned selected word is clipped or duplicated. Alignment uncertainty and audible join naturalness remain unverified. The three-piece description and 61-word claim are inaccurate for the actual file: it is a **13-phrase pause-shortened edit, 62 whitespace/alignment tokens**, selected from three sentence groups.

Additional bookkeeping defect: build_vo subtracts the 12 ms fade twice from its timestamp cursor, but removes it only once from the concatenated PCM. The first join maps correctly; captions/marks become 12 ms early for each subsequent join (up to 132 ms). The metadata number onset 4.460 s is therefore 24 ms early; reconstructed PCM places 70,000 at **4.484 s**. Existing overlay starts 5.440 s, approximately **0.956 s late**. A future authorized rebuild must derive marks from actual output samples and animate its single number/timeline call-out at that onset, after 2 s and clear of the title. This report does not claim that defect was repaired.

## Rendered title and metadata errata

Hashed existing NAS staged master: `87c5bebcede20fa104ceb4b3c5d151c7ebbeb1c33f433360633749ee461c33db`, matching v03 metadata and the previous Chief review. Extracted decoded frames at 8.967, 9.000, 9.033, 9.200, 13.800, 13.967, 14.000 and 14.033 s; see title_bounds.jpg and individual portrait evidence frames. Title is absent at 9.000 (zero-alpha start), visible by 9.033, fully established at 9.200, still visible at 13.800, faded out by 13.967, and absent at 14.000. These agree with the assembler's **9–14 s enable interval and 0.2 s edge fades**, not V03_REBUILD.md's 10.5–16 s claim.

Treat this report as an erratum to EXCERPT_LOCK.md and V03_REBUILD.md on the unmerged worker branch. The old assembler's whole-sentence/Gliese/14 KM/Gaia cover comments are stale; its actual edit is the 13-piece map here, the teach card is 70,000 YEARS AGO, and its cover code starts from the existing Sun source. No old file/header or metadata was overwritten merely to make v03 look corrected. With no successful preflight there is no v04 metadata, new master or final gates to certify.

## Next action

J4381 independently reviews this shelving recommendation and exact evidence; producer codex must not approve its own output. It can ask the elected Chief to update original J4374 with the resulting decision. Do not upload or send v03 to UAT. No decision waits on Ben.

Operational note: the Mini had 7.1 GiB free. Required detached nas_offload.py --apply completed successfully but found no eligible old scratch (7,330 MB before and after). Log: `~/_desk/logs/J4380-disk-retry.log`; done file exit 0. No files moved or deleted. Evidence/worktree are on MiniWork. Session capability record correctly claims no demonstrated audio or moving-video perception.
