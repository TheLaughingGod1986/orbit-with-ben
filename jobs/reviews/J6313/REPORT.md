# J6313 — Slot 1 Orbit orphaned `tmp_pack_*` cleanup report

17 December 2026, 23:16–23:18 UTC; worker: `macbook-2` (supersedes `J5651`).

## Scope & authorization

Executed under the Acting Chief ruling (`gemini`, 17 Dec 2026) superseding `J5651`: remove **only** orphaned regular non-symlink `tmp_pack_*` files strictly older than 2 hours (`mtime < now - 7200s`) inside the Slot 1 Orbit clone pack directory (`worker/orbit-with-ben/.git/objects/pack/`).

- `git prune` was **not** run (loose unreachable objects untouched).
- `pack-*.pack`, `pack-*.idx`, and all other files in the pack directory were untouched (`70` files before and after).
- No other clone, no NAS (`/Volumes/data`), no spend, and no YouTube/Studio changes.

## Pre-unlink process check

- Checked active processes (`ps`, `pgrep -ax git`) and open files (`lsof +D` on Slot 1 pack directory) immediately prior to unlinking.
- Active `git` executables: **0**.
- Open files in Slot 1 pack directory: **0**.
- A Slot 1 queue-picker Python process (`scripts/jobs.py next --agent macbook`) was running; it had no `git` child process and no open handles in the pack directory, and was not touched.

## Before vs after measurements

| Measurement | Before | After | Delta |
| --- | ---: | ---: | ---: |
| Slot 1 `tmp_pack_*` files (>2 h, regular, non-symlink) | 510 | 0 | -510 |
| Slot 1 `tmp_pack_*` bytes | 104,528,776,876 | 0 | -104,528,776,876 (-104.53 GB / -97.35 GiB) |
| Slot 1 non-`tmp_pack_*` files in pack dir | 70 | 70 | 0 |
| Slot 1 `count-objects -v` `garbage` | 510 | 0 | -510 |
| Slot 1 `count-objects -v` `size-garbage` (KiB) | 102,078,883 | 0 | -102,078,883 |
| MacBook `/` `df -k` available (KiB) | 127,463,752 | 229,522,888 | +102,059,136 |
| MacBook `/` `df -k` available (bytes) | 130,522,882,048 | 235,031,437,312 | +104,508,555,264 (+104.51 GB / +97.33 GiB) |
| Slot 2 `tmp_pack_*` files (read-only check) | 0 | 0 | 0 |

### Eligible file mtime range (Slot 1, before)

- All 510 `tmp_pack_*` files were regular non-symlink files with mtimes between `2026-12-11T00:49:49Z` and `2026-12-12T15:09:02Z` (all well over 2 hours old; `0` ineligible `tmp_pack_*` files).

### Unlink execution & per-path guards

Unlinked via Python `Path.unlink()` between `2026-12-17T23:16:58Z` and `2026-12-17T23:17:01Z`, enforcing all four required guards per path prior to unlinking:

1. `p.parent.resolve() == pack_dir.resolve()`
2. `p.name.startswith("tmp_pack_")`
3. `p.is_file() and not p.is_symlink()`
4. `(now - p.stat().st_mtime) > 7200`

Result: **510 files removed**, **104,528,776,876 bytes removed**, **0 skipped**, **0 remaining** `tmp_pack_*` files.

## `git count-objects -v` on Slot 1

Before (`2026-12-17T23:16:24Z`, exit 0):

```text
count: 6258
size: 1635968
in-pack: 361267
packs: 23
size-pack: 2190205
prune-packable: 0
garbage: 510
size-garbage: 102078883
```

After (`2026-12-17T23:17:20Z`, exit 0):

```text
count: 6261
size: 1635980
in-pack: 361267
packs: 23
size-pack: 2190205
prune-packable: 0
garbage: 0
size-garbage: 0
```

## Post-cleanup verification

- `git -C worker/orbit-with-ben fsck --connectivity-only`: **exit 0** (reported only pre-existing dangling commits/trees; zero connectivity or object integrity errors).
- `git -C worker/orbit-with-ben fetch -q origin +refs/heads/main:refs/remotes/origin/main`: **exit 0**.
- Post-fetch Slot 1 `tmp_pack_*` count: **0**.

## Slot 2 read-only check

- Directory: `worker/slot2/orbit-with-ben/.git/objects/pack/` (exists; read-only check only, unmodified).
- `tmp_pack_*` count: **0** (`0` bytes).
- Other pack directory files: `49`.
