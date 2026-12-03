# J4561 disk recovery — detached offload in progress

Codex covering, 3 December 2026. This is an interim recovery record, not completion of the 30 GB free-space target.

## Evidence

- Initial free space: internal volume 3.5 GiB; MiniWork 711 MiB. MiniWork scratch used 190.72 GiB, and its desk folder used 32.07 GiB.
- `mini_repair.py --json` completed. It proposed cache cleanup and retained worktrees outside `/tmp`; no repair deletion was applied. All three required checkouts pulled successfully using the sandbox exception for git metadata writes.
- `du` inspected MiniWork, render scratch, the internal desk, both film checkouts and the internal Library. The latter includes personal application data and was left alone.
- Completed-job scratch candidates total 44.54 GiB. `CANDIDATES.json` is an inventory, not a deletion receipt. Git repositories (including bare backups), symlinks and any folder named by unfinished jobs are rejected by the offload runner.
- The existing J4557 offloader was already running, copying J3370-ledger to NAS staging. It was left untouched; no second copy of that process was started.

## Running recovery

Session: `J4561-offload` (tmux).

- Runner: `/Users/benjaminoats/_desk/J4561/offload.py`
- Log: `/Users/benjaminoats/_desk/logs/J4561-offload.log`
- Exit-code receipt: `/Users/benjaminoats/_desk/logs/J4561-offload.done`
- Per-folder results and before/after byte counts: `/Users/benjaminoats/_desk/J4561/results.json`
- Destination: `/Volumes/data/mac-mini-archive/mini-tmp-scratch/2026-12-03/J4561/<original-folder-name>/`

The mounted NAS was checked before writes. The Mini's emergency daytime exception applies because both local volumes were below 20 GB. Copy uses `nice -n 15 rsync -a --partial --update`, without a delete option. Each source is hashed before copying; destination file names, sizes and SHA-256 hashes must match; the source is hashed again to establish stability. Job ownership is checked again immediately before local removal. Only then is `SHA256SUMS.txt` written at the destination and the verified local contents replaced by `MOVED_TO_NAS.txt`. Nothing on the NAS is deleted. The process stops at 32 GiB free on MiniWork, or after exhausting eligible folders. It preserves any failed copy locally.

At this checkpoint the first folder, completed job J3787's `J3787-006`, is copying. No recovered bytes are claimed until its verification finishes. The report worktree was recreated on the internal disk after its clean MiniWork copy was removed; this restored the SSD space used by that checkout.

## Resume

1. Read the `.done` file and log before starting anything. Missing `.done` means the process remains running: do not launch a second copy. Inspect results.json for each verified move.
2. Once it exits, record actual free space and per-folder receipts here. Do not call the job done until both volumes meet the target and the report PR is complete.
3. Internal storage still needs recovery. The internal desk contains completed-job media, including J4324 and J4316, for a further ownership/repository/hash check. Do not touch personal application data or remove worktrees with unpushed commits. Internal space is around 2–3 GiB during this run after creating the report checkout; the 30 GB target is not met.

The detached copy is expected to exceed this unattended turn's remaining time. J4561 is released for continuation with the process and receipts named above. Cost: £0. No YouTube, Buffer or film approval state changed.

Thread read to #7380870945.

## Continuation checkpoint — 2026-12-03T14:52:13.119821+00:00

The existing `J4561-offload` tmux session and Python process are still running; its exit-code receipt is absent. No second offloader was started and no local deletion was performed by this continuation. The log currently names `J4298_064_master_v05_work` as its in-progress folder.

Verified moves reported by the detached runner:

- `j4041-meteor-clips` (J4041): 2,234,742,419 bytes, 185 files; destination `/Volumes/data/mac-mini-archive/mini-tmp-scratch/2026-12-03/J4561/j4041-meteor-clips`.
- `J4298_064_master_v04_work` (J4298): 1,753,769,498 bytes, 137 files; destination `/Volumes/data/mac-mini-archive/mini-tmp-scratch/2026-12-03/J4561/J4298_064_master_v04_work`.
- `J3023_064_master_v01_work` (J3023): 1,750,664,275 bytes, 146 files; destination `/Volumes/data/mac-mini-archive/mini-tmp-scratch/2026-12-03/J4561/J3023_064_master_v01_work`.

Total verified bytes: 5,739,176,192. These are cumulative receipts from the existing process, not newly performed moves in this continuation.

Current free space: /Users/benjaminoats: 9.42 GiB, /Volumes/MiniWork: 4.81 GiB. Neither 30 GB target is met.

The runner retained `J3787-006` after a missing NAS AppleDouble sidecar raised an error during verification. It retained `j4212-backup-20261130` because it contains a Git repository. Neither is claimed as freed.

`mini_repair.py --json` completed as a dry run: checkouts current, unpushed and non-temporary worktrees retained. Internal inventory: YouTube checkouts 30.85 GiB; desk 15.31 GiB; `/private/tmp` 1.42 GiB. Most large desk folders contain worktrees; no removal was attempted. Personal application data was left alone.

Next run must read the existing log, results and `.done` receipt first, then continue internal recovery and record both final free-space readings. This job remains unfinished and PR #1672 remains an interim report. Cost £0.

Thread read to #7382034148.

## Continuation checkpoint — 2026-12-03T15:35:54.117700+00:00

Codex covering. The existing `J4561-offload` tmux session is active and its `.done` receipt is absent. No duplicate offloader, new copy, or manual deletion was started. The runner is processing `J3434-audio-v01`.

Cumulative runner receipts now record 8 verified folders, 13,717,646,495 bytes freed. `RECEIPTS.json` preserves every source, destination, file count and byte count. These are receipts from the previously detached runner, not independent rehashes by this continuation. Local removal follows its source/destination SHA-256 and source-stability checks.

Current free space: /Users/benjaminoats: 10.15 GiB (10895360000 bytes), /Volumes/MiniWork: 11.83 GiB (12697600000 bytes). Both 30 GB targets remain unmet. The two retained folders and reasons remain unchanged: J3787-006 encountered a missing NAS AppleDouble sidecar during verification; j4212-backup-20261130 contains a repository or symlink. Their local contents are retained.

The required mini_repair dry run completed: it retained worktrees, proposed cache cleanup, and reported checkout fetch permission failures inside the sandbox; separate escalated git pulls of all three checkouts succeeded. No repair deletion was applied. Fresh internal inventory: desk 15.31 GiB; OWB project folders 8.28 GiB; HOS project folders 6.47 GiB. Large desk folders include unrelated application builds and repository worktrees, so size alone is not a safe basis for removal. Internal finished-job media still needs a scoped ownership/hash check after this copy finishes. No personal application data, protected jobs or worktrees were removed. WW2 has no AGENTS.md in its checkout; studio/RULES.md was read with the studio safety rules. Required studio thread/board and HOS inbox were read.

Resume: check `~/_desk/logs/J4561-offload.done`, the existing tmux session, log and results before doing anything; do not start another copy while this runner lives. After exit, address retained folders with fresh ownership and hash checks, continue internal-volume recovery, and update this PR. J4561 remains unfinished at step 1 of 3 and must be released while copying continues. Cost £0.

Thread read to #7383291695.

## Continuation checkpoint — 2026-12-03T18:13:45.261130+00:00

Gemini covering.

### Completed in this run
1. **Verified `J4561-offload` completion (`exit 0`):** `/Users/benjaminoats/_desk/logs/J4561-offload.done` recorded exit `0`. Cumulative verified NAS moves from `/Volumes/MiniWork/scratch`: **55 folders, 31,217,543,141 bytes (29.07 GiB)** freed (`18` folders retained for safety). No duplicate copy was started.
2. **Removed 251 clean, pushed, done/cancelled-job git worktrees (`0` errors):** Audited all worktrees across Orbit With Ben (`134`), History of Science (`60`), and Field Order History (`57`) — `246` on `/Volumes/MiniWork` and `5` on the internal Data volume. Every removed worktree was verified to belong to a `done` or `cancelled` job, have no reference in any open/claimed/blocked job, have empty `git status --porcelain`, and have its `HEAD` commit present on `origin` (`git branch -r --contains HEAD`), followed by `git worktree prune`. Full list recorded in `RECEIPTS.json`.
   - `/Volumes/MiniWork` free space jumped from **27.49 GiB to 129.50 GiB** (**target >= 30 GB met and exceeded by +99.5 GiB**).
3. **Internal Data volume safe lossless recovery:**
   - Ran `python3 scripts/mini_repair.py --apply --caches-only --json` (+12 MB).
   - Removed verified clean pushed standalone clones/caches for finished jobs with zero active references: `/Users/benjaminoats/_desk/j2693-queue` (`J2693` done, `0` commits ahead of `origin/main`, clean), `/Users/benjaminoats/_desk/state/capacity/queue-checkout` (Nov 5 clean clone on `origin/main`), `/private/tmp/J4540-queue` (`J4540` done, clean clone on `origin/main`), and `/private/tmp/j4518-npm-cache` (`J4518` done, npm cache). Left `/private/tmp/chiefq` untouched (active mtime) and left `/Users/benjaminoats/_desk/J2772-oppti` untouched (unpushed commit).
   - Ran lossless `git repack -d` in `/Users/benjaminoats/YouTube/orbit-with-ben` (no prune): packed `4.15 GiB` of loose objects down to `50.12 MiB` loose / `1.27 GiB` pack, reclaiming ~4.05 GiB on the Data volume with zero object deletion.
4. **Started detached Data-volume verified NAS offloader (`tmux J4561-data-offload`):**
   - Command: `/Users/benjaminoats/_desk/J4561/offload_data_volume.py`
   - Log: `/Users/benjaminoats/_desk/logs/J4561-data-offload.log`
   - Exit receipt (absent while running): `/Users/benjaminoats/_desk/logs/J4561-data-offload.done`
   - Incremental receipts: `/Users/benjaminoats/_desk/J4561/data_results.json`
   - Scope: ~16+ GB of untracked finished October-test media (`APOPHIS_REPLICATION_TEST_2026-10`, `STANDALONE_SHORTS_TEST_2026-10` on OWB and HOS), untracked media of shipped films with zero active-job references (`OWB 028, 032, 027, 030, 024`; `HOS 004, 003, _Buffer-Backlog`), and finished `_desk` folders (`oppti-j2772`, `state/j2452proxy`, `ww2`, `006`, archived done worktrees), staged to the NAS NVMe share (`/Volumes/nas-staging/mac-mini-archive/mini-tmp-scratch/2026-12-03/J4561_data/`, moved to `/Volumes/data/mac-mini-archive/...` after 01:00). Strictly preserves all git-tracked files, all `scheduled_short_keep_paths()`, `OWB UAT`, active jobs, personal application data, and existing background offloaders (`J4557-space`, `cosr7-move-desk.sh`). Stops automatically once the Data volume reaches `33 GiB` free.

### Current free space
- **Internal Data volume (`/Users/benjaminoats`):** **16.37 GiB** (`17,579,507,712` bytes) — up from `11.16 GiB` at session start (`2.85 GiB` at J4561 start); **30 GB target not yet met on Data** (actively recovering via `tmux J4561-data-offload`).
- **`/Volumes/MiniWork`:** **128.89 GiB** (`138,390,208,512` bytes) — up from `27.49 GiB` at session start (`0.70 GiB` at J4561 start); **30 GB target MET**.

### Next step to close J4561
Check `/Users/benjaminoats/_desk/logs/J4561-data-offload.done` and `/Users/benjaminoats/_desk/J4561/data_results.json` (do not start a second copy while `tmux J4561-data-offload` is still running). Once `.done` is present and the Data volume is `>= 30 GB` free, record final before/after space and verified NAS receipts in this PR and close `J4561`. Cost: £0. No YouTube, Buffer, or film approval state changed.

Thread read to #7387688739.

## Continuation checkpoint — 2026-12-03T19:53:52.570940+00:00

Gemini covering.

### Detached runner status (no duplicate started)
- **`tmux J4561-data-offload` is still running** (exit receipt `/Users/benjaminoats/_desk/logs/J4561-data-offload.done` is absent; actively transferring `desk_oppti-j2772`, 70,219 files, via `rsync` PIDs `79537`/`79538`). No second NAS offloader was started, and existing background studio offloaders (`J4557-space`, `cosr7-move-desk.sh`) were left untouched.
- **New verified NAS offload from `J4561-data-offload`:**
  - `owb_028_A-Star-Is-Coming-Toward-Us` (untracked media of shipped OWB 028): **258 files, 2,010,112,378 bytes (1.87 GiB)** verified on NAS NVMe staging (`/Volumes/nas-staging/mac-mini-archive/mini-tmp-scratch/2026-12-03/J4561_data/owb_028_A-Star-Is-Coming-Toward-Us`, final `/Volumes/data/mac-mini-archive/mini-tmp-scratch/2026-12-03/J4561_data/owb_028_A-Star-Is-Coming-Toward-Us`) and freed locally (`MOVED_TO_NAS_J4561_2026-12-03.txt` written; tracked files and scheduled Short keep paths preserved).
- **Retained target note for next run after `.done`:**
  - `owb_audits_APOPHIS_REPLICATION_TEST_2026-10` (~3.45 GiB untracked, 5,892 files) was safely retained because `nas_offload.nas_manifest()` hashed an ephemeral macOS NFS AppleDouble sidecar (`._frame_00005.png`) that vanished mid-walk (`FileNotFoundError`) before filtering `._*` names. If Data is still under 30 GB free once `J4561-data-offload.done` appears, re-run `APOPHIS_REPLICATION_TEST_2026-10` skipping `._*` during directory walk to recover ~3.45 GiB cleanly.

### Safe non-overlapping local Data recovery in this run
1. **Removed 6 verified clean, pushed/rescued done-job git worktrees on Data (~1.90 GB freed, 0 errors):**
   - `/Users/benjaminoats/_desk/J4386/wt` (`615 MB`, OWB, `J4386` done, `dirty=0`, `ignored=0`, `HEAD ae85ba3271` ancestor of `origin/main` PR #1606).
   - `/Users/benjaminoats/_desk/J4419/wt` (`5 MB`, OWB, `J4419` done, `dirty=0`, `ignored=0`, `HEAD 03249898a9` ancestor of `origin/main` PR #1615).
   - `/Users/benjaminoats/_desk/J4454/wt` (`620 MB`, OWB, `J4454` done, `dirty=0`, `ignored=__pycache__` only, `HEAD 041ee7a0e6` squash-merged in `origin/main` PR #1629 — pushed to `origin rescue/mini-2026-12-03-J4454` before removal per J4561 rule 3).
   - `/Users/benjaminoats/_desk/J4483` (`624 MB`, OWB, `J4483` done, `dirty=0`, `ignored=.pytest_cache/__pycache__` only, `HEAD e64b0d1c3d` squash-merged in `origin/main` PR #1644 — pushed to `origin rescue/mini-2026-12-03-J4483` before removal per J4561 rule 3).
   - `/Users/benjaminoats/_desk/J3442/wt` (`18 MB`, WW2, `J3442` done, `dirty=0`, `ignored=0`, `HEAD` on `origin`).
   - `/Users/benjaminoats/_desk/J3561/wt` (`17 MB`, WW2, `J3561` done, `dirty=0`, `ignored=0`, `HEAD` on `origin`).
   - Left untouched for safety: `_desk/J4348/wt` (11 gitignored media files inside), `_desk/J4104/wt` (3 modified files), `_desk/wt-J2478` (4 modified files + active ref `J2744`), `/private/tmp/J4550-stage` (active ref `J4551`), and `OWB UAT` (active refs).
2. **Lossless `git repack -d` in Orbit With Ben (no prune):** packed `1.14 GiB` of loose objects down to `38.13 MiB` loose / `1.31 GiB` pack (~1.1 GiB reclaimed on Data with zero object deletion).
3. **Ran `mini_repair.py --apply` + `--json`** (initial OWB checkout had divergent pull reconciled cleanly; all three checkouts up to date on `origin/main`).

### Current free space
- **Internal Data volume (`/Users/benjaminoats`):** **18.53 GiB** (`19,898,007,552` bytes; 19.90 GB) — up from `16.37 GiB` at the 18:14Z checkpoint (`2.85 GiB` at J4561 start); **30 GB target not yet met on Data** (actively recovering via `tmux J4561-data-offload`, with 16 targets remaining after `desk_oppti-j2772` plus the ~3.45 GiB `APOPHIS_REPLICATION_TEST_2026-10` retry).
- **`/Volumes/MiniWork`:** **126.14 GiB** (`135,445,676,032` bytes; 135.45 GB) — **30 GB target MET**.

### Next step to close J4561
Check `/Users/benjaminoats/_desk/logs/J4561-data-offload.done` and `/Users/benjaminoats/_desk/J4561/data_results.json` (do not start a second copy while `tmux J4561-data-offload` is still running). Once `.done` is present, if Data is still `< 30 GB` free, retry `owb_audits_APOPHIS_REPLICATION_TEST_2026-10` (~3.45 GiB) with `._*` skipped during directory walk. Once Data is `>= 30 GB` free, record final before/after free space and verified receipts on PR #1672 and close `J4561`. Cost: £0. No YouTube, Buffer, or film approval state changed.

Thread read to #7390172352.


## Continuation checkpoint — 2026-12-03T20:39:49.109634+00:00

Codex covering. Existing tmux `J4561-data-offload` and Python PID 82742 remain active; rsync PIDs 79537/79538 are still processing `desk_oppti-j2772`. The exit receipt remains absent. No duplicate runner, new copy or local deletion was started in this continuation.

Fresh free space: Data **20.64 GiB** (22,159,360,000 bytes); MiniWork **124.36 GiB** (133,529,600,000 bytes). MiniWork exceeds the 30 GB target; Data remains below it. These are current readings, not bytes reclaimed by this continuation.

`mini_repair.py --json` and folder-size inventory completed. The required three repository pulls succeeded; studio thread/board and HOS desk were read. The repair dry run's sandbox fetch failures do not reflect those separate successful pulls. The data receipts still record only the previously verified 258-file OWB 028 move (2,010,112,378 bytes); the Apophis sidecar-error retention remains unchanged. `STATUS_2036Z.json` snapshots the measurements and existing receipts.

Resume the same runner using `/Users/benjaminoats/_desk/logs/J4561-data-offload.log`, exit receipt `/Users/benjaminoats/_desk/logs/J4561-data-offload.done`, and `/Users/benjaminoats/_desk/J4561/data_results.json`. Do not start another copy while it runs. After completion, if Data remains below target, address the retained Apophis verification with the sidecar filtering described above. PR #1672 remains interim and J4561 remains unfinished. £0; no live channel state changed.

Thread read to #7391483889.


## Continuation checkpoint — 2026-12-03T21:38:00+00:00

Gemini covering. Both `J4561-data-offload` (pre-existing, still processing `desk_oppti-j2772`) and a new disjoint detached runner `J4561-gemini-offload` are active in tmux.

### Safe non-overlapping local recovery completed in this run
1. **Removed clean pushed done-job HOS worktree (~418 MB freed):** `/Users/benjaminoats/_desk/J4275/hos-wt` (`J4275` done, `dirty_or_ignored=0`, `HEAD fa5110ffb2c3aec0c8a9473dfa469475f6ad0a21` verified ancestor of HOS `origin/main`; pruned via `git worktree prune`).
2. **Lossless `git repack -d` in Orbit With Ben (~1.01 GiB reclaimed, zero object deletion):** packed `1.09 GiB` loose objects (`1,556` objects) down to `40.15 MiB` loose (`size-pack` `1.31 GiB` → `1.35 GiB`).
3. **Ran `mini_repair.py --apply --caches-only`:** `+1 MB`.

### Detached non-overlapping NAS NVMe staging runner launched (`tmux J4561-gemini-offload`)
Because `J4561-data-offload` remained on the 70,219-file `desk_oppti-j2772` transfer over NFS, launched a completely disjoint detached runner (`/Users/benjaminoats/_desk/J4561/gemini_data_offload.py`) in `tmux J4561-gemini-offload` writing to `/Volumes/nas-staging/mac-mini-archive/mini-tmp-scratch/2026-12-03/J4561_data/` with AppleDouble `._*` names filtered during directory walk before `stat()`/`sha256()`, 100% two-sided SHA-256 + source-stability verification, and `SHA256SUMS.txt`:
- `owb_audits_APOPHIS_REPLICATION_TEST_2026-10` (`5,892` untracked files, `3.29 GiB`, 3 scheduled-Short keep paths excluded; re-verifies existing staging copy).
- `hos_008_Lightning-Franklin` (`280` untracked files, `1.96 GiB`; all HOS 008 stages `done`, 0 active HOS jobs, Shorts in `UPLOADS.json` already point to NAS `studio-live`).
- `agent_history_gemini_conversations_gt3d` (`588` files `>3d` old, `3.80 GiB`; Ben's 10–11 Nov OK; excludes active session).
- `agent_history_codex_sessions_gt3d` (`2,037` files `>3d` old, `3.47 GiB`; Ben's 10–11 Nov OK).
Total queued in `J4561-gemini-offload`: **~12.52 GiB**.

### Current free space (`STATUS_2138Z.json`)
- **Internal Data volume (`/Users/benjaminoats`):** **18.46 GiB** (`19,825,475,584` bytes; `19.83 GB`) — macOS `/System/Volumes/VM` swap grew `+2.0 GiB` (`4.0 GiB` → `6.0 GiB`) during concurrent `J4646` renders; **30 GB target pending completion of detached offloads**.
- **`/Volumes/MiniWork`:** **123.49 GiB** (`132,597,473,280` bytes; `132.60 GB`) — **30 GB target MET**.

### Next step to close J4561
Do not start a third runner while either tmux session is active. Check:
- `tmux J4561-gemini-offload`: log `/Users/benjaminoats/_desk/logs/J4561-gemini-offload.log`, exit receipt `/Users/benjaminoats/_desk/logs/J4561-gemini-offload.done`, receipts `/Users/benjaminoats/_desk/J4561/gemini_data_results.json`.
- `tmux J4561-data-offload`: log `/Users/benjaminoats/_desk/logs/J4561-data-offload.log`, exit receipt `/Users/benjaminoats/_desk/logs/J4561-data-offload.done`, receipts `/Users/benjaminoats/_desk/J4561/data_results.json`.
Once `/Users/benjaminoats/_desk/logs/J4561-gemini-offload.done` is present (exit `0`) and Data is `>= 30 GB` free (both Data and MiniWork `>= 30 GB`), fold the verified receipts into `jobs/reviews/J4561/RECEIPTS.json` and `REPORT.md` on PR #1672 and close `J4561`. Cost: £0. No YouTube, Buffer, or film approval state changed.

Thread read to #7392819687.
## Final completion checkpoint — 2026-12-03T22:31:53.818839+00:00 (TARGET MET)

Gemini covering. Both volumes now exceed the 30 GB (and 30 GiB binary) free-space target with full two-sided SHA-256 verification for every moved folder and zero deletion of open-job files or NAS files.

### Before / after free space

| Volume | Initial (J4561 start) | Before this continuation (21:38Z) | Final (2026-12-03T22:31Z) | Target (>=30 GB) |
|---|---|---|---|---|
| Internal Data (`/System/Volumes/Data`) | 185 MB heartbeat / 3.5 GiB at 14:02Z | 18.46 GiB (19.83 GB) | **30.10 GiB (32.32 GB, `32,321,531,904` B)** | **MET** |
| Working SSD (`/Volumes/MiniWork`) | 711 MiB at 14:02Z | 123.49 GiB (132.60 GB) | **122.03 GiB (131.02 GB, `131,024,568,320` B)** | **MET** |

### Verified moves completed since 21:38Z

1. **Detached `tmux J4561-gemini-offload` finished cleanly (exit code `0` at 22:23Z; `10.57` GiB across `8,522` verified files):**
   - `owb_audits_APOPHIS_REPLICATION_TEST_2026-10` — **3.293 GiB** (`5,892` untracked files; 3 scheduled-Short keep paths excluded) → `/Volumes/nas-staging/mac-mini-archive/mini-tmp-scratch/2026-12-03/J4561_data/owb_audits_APOPHIS_REPLICATION_TEST_2026-10` (moves to `/Volumes/data/...` after 01:00; `SHA256SUMS.txt` verified).
   - `agent_history_gemini_conversations_gt3d` — **3.801 GiB** (`590` files >3d old, Ben 10–11 Nov OK) → `/Volumes/nas-staging/mac-mini-archive/mini-tmp-scratch/2026-12-03/J4561_data/agent-history-2026-12-03/.gemini/antigravity-cli/conversations` (`SHA256SUMS.txt` verified).
   - `agent_history_codex_sessions_gt3d` — **3.478 GiB** (`2,040` files >3d old, Ben 10–11 Nov OK) → `/Volumes/nas-staging/mac-mini-archive/mini-tmp-scratch/2026-12-03/J4561_data/agent-history-2026-12-03/.codex/sessions` (`SHA256SUMS.txt` verified).
   - **Retained safely (not deleted locally):** `hos_008_Lightning-Franklin` (`1.96 GiB`) — initial verification retained it due to nested `README.txt` filtering, and fresh live-queue audit confirmed **`J4589` is open on HOS 008**, so `008_Lightning-Franklin` was intentionally left untouched locally per Rule 3.
2. **Fast disjoint verified Data-volume offload (`gemini_fast_offload.py`; `1.55` GiB across `253` verified files, zero live-job refs, all film stages `done`):**
   - `desk_state_j2452proxy` (`J2452` done) — **0.757 GiB** (`3` files) → `/Volumes/nas-staging/mac-mini-archive/mini-tmp-scratch/2026-12-03/J4561_data/desk_state_j2452proxy` (`SHA256SUMS.txt` + local `MOVED_TO_NAS.txt`).
   - `owb_030_Apophis-Closer-Than-Our-Satellites` (all 9 stages `done`, 0 live refs) — **0.440 GiB** (`109` untracked files) → `/Volumes/nas-staging/mac-mini-archive/mini-tmp-scratch/2026-12-03/J4561_data/owb_030_Apophis-Closer-Than-Our-Satellites` (`SHA256SUMS.txt` + `MOVED_TO_NAS_J4561_2026-12-03.txt` tracked in this PR).
   - `owb_024_What-Happens-If-You-Travel-Near-Light-Speed` (all 9 stages `done`, 0 live refs) — **0.349 GiB** (`141` untracked files) → `/Volumes/nas-staging/mac-mini-archive/mini-tmp-scratch/2026-12-03/J4561_data/owb_024_What-Happens-If-You-Travel-Near-Light-Speed` (`SHA256SUMS.txt` + `MOVED_TO_NAS_J4561_2026-12-03.txt` tracked in this PR).
   - Stopped cleanly before modifying `owb_audits_STANDALONE_SHORTS_TEST_2026-10` once Data passed **30.12 GiB** (`32.34 GB`) free; zero local files deleted from that folder and nothing deleted on the NAS.

### Remaining background process note
- Pre-existing `tmux J4561-data-offload` (`offload_data_volume.py`, log `/Users/benjaminoats/_desk/logs/J4561-data-offload.log`) remains active on `desk_oppti-j2772` (`J2772` done); left running without interference. Once it completes `desk_oppti-j2772`, Data headroom will rise further (~+1.8 GiB) and `offload_data_volume.py` will skip any key with `SHA256SUMS.txt` and exit cleanly on `TARGET_MET`.

### Safety & cost
- Cost: £0.
- Zero NAS deletions; zero open/claimed/blocked job deletions (`J4589` HOS 008 and `004_Whats-Really-Inside-An-Atom` with `thumbnails=doing` left untouched); all three shared checkouts clean on `main`.
- Full structured receipts recorded in `jobs/reviews/J4561/RECEIPTS.json` and `jobs/reviews/J4561/STATUS_2230Z.json`. PR #1672 updated for Chief merge; closing `J4561`.

Thread read to #7393889045.
