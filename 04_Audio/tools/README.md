# Orbit audio + packaging tools

Shared CLIs for ElevenLabs production audio and vidIQ title gates.

Auth: `ELEVENLABS_API_KEY` **or** Firebase bearer (same caches as VO generators —
`/tmp/elevenlabs_bearer.txt`, project `.elevenlabs_bearer`, Playwright profile).

| Endpoint | Bearer OK? | API key (`~/.config/elevenlabs/api_key`) |
|----------|------------|------------------------------------------|
| TTS / Music / STT | yes | yes |
| Sound generation (SFX) | **no** | **required** (same key as ElevenLabs MCP) |

The Cursor ElevenLabs MCP wrapper reads `~/.config/elevenlabs/api_key`. Our CLIs
use that file automatically (or `ELEVENLABS_API_KEY` / `ELEVENLABS_API_KEY_FILE`).

## Commands

### 1. SFX from script cues

Requires `ELEVENLABS_API_KEY` for `--generate` (Firebase bearer is not accepted on
`/v1/sound-generation`).

```bash
cd 04_Audio/tools

# Parse [SFX: …] tags → manifest
python3 generate_sfx_from_script.py \
  --script ../../02_Video-Projects/003_Exoplanets-Strangest-Alien-Worlds/01_Script/exoplanets_script_master_v01.md \
  --out-dir ../../02_Video-Projects/003_Exoplanets-Strangest-Alien-Worlds/06_Sound-Effects/generated_v01

# Generate (costs credits; needs API key)
export ELEVENLABS_API_KEY=…   # https://elevenlabs.io/app/settings/api-keys
python3 generate_sfx_from_script.py --script … --out-dir … --generate --duration 3
```

### 2. Music bed

```bash
python3 generate_music_bed.py \
  --project exoplanets \
  --script ../../02_Video-Projects/003_…/01_Script/exoplanets_script_master_v01.md \
  --out-dir ../../02_Video-Projects/003_…/05_Music \
  --length-ms 180000

python3 generate_music_bed.py … --generate   # costs credits
```

### 3. VO → captions (Scribe)

```bash
python3 transcribe_vo.py \
  --audio ../../02_Video-Projects/003_…/02_Voiceover/05_Master/<master>.mp3 \
  --out-dir ../../02_Video-Projects/003_…/02_Voiceover/06_Captions
```

Writes `.srt`, plain transcript, and raw JSON word timestamps.

### 4. vidIQ title score sheet

```bash
python3 vidiq_title_score_sheet.py \
  --project-dir ../../02_Video-Projects/004_JWST-Discoveries-That-Change-Everything
```

Opens/creates `11_Upload-Package/Titles/VIDIQ_TITLE_SCORE_SHEET.md`. Fill scores
in the vidIQ web app / extension (automation profile must be logged in).

### 5. Fix playback lag (VFR / VideoToolbox)

Smooth audio + stuttery picture on YouTube/Shorts/social is almost always a
variable-frame-rate delivery file (Shorts used `h264_videotoolbox`). Remaster
in place, then **Studio Replace** so view counts stay on the original video id.

```bash
python3 04_Audio/tools/test_orbit_cfr_delivery.py
python3 04_Audio/tools/fix_published_playback_lag.py --apply
python3 00_Brand/Channel-Setup/audits/_replace_media_in_place.py --dry-run
```

See `docs/PLAYBACK_LAG_FIX.md`.

## Pipeline slot

| Step | When | Tool |
|------|------|------|
| Title gate | Before VO lock | `vidiq_title_score_sheet.py` + live vidIQ |
| VO | After title lock | existing `_generate_vo_v01.py` |
| Captions | After VO master | `transcribe_vo.py` |
| SFX | During / before edit | `generate_sfx_from_script.py --generate` |
| Music bed | During / before edit | `generate_music_bed.py --generate` |

Package checklist: `00_Brand/Channel-Setup/templates/PRODUCTION_CHECKLIST_V2.md`

## Voice lock (British)

All long-form VO uses **Ben Orbit Narrator** (`kDch6ACCIpqgQ0NsU9kk`) — Ben’s
British Instant Voice Clone. Constants: `orbit_voice.py`. Do not substitute
another ElevenLabs voice unless the channel voice is explicitly redesigned.


**11 Dec 2026 · Ben's blind voice picks (J5533/J5550):** Orbit **A**, “Actually a for orbit”; History of Science **D**, “D on history of science”; Field Order History **D**, “FOH D”. New `vo_take.py --script` longs use Orbit storyteller (stability 0.0, speed 1.00) or HOS/FOH natural (stability 0.5, speed 0.98). `--text` and `--text-file` keep legacy speed 1.04, as do films with a legacy `_TAKE.json`. Use `--channel owb|ww2|hos` when the output path does not identify the channel; `--voice-preset long|legacy` is an explicit override. The voice and model stay locked. Sent settings and API-history applied settings are recorded in take receipts and the ledger; missing API history remains unknown, never inferred.

**J5550 additions, 11 Dec 2026:** Ben: “Yes add the storyteller test on the next FOH film”. The next new FOH long uses storyteller once (`voice_tests.json`, test 8); legacy films are skipped, receipts mark the test, and the film worker commits the consumed counter. The test film's pickups must explicitly use storyteller. Ben also agreed: “Sleep films: never A. They need steady and slow; D, or even C. I like this”. Orbit sleep/calm/Journey films default to natural, allow `--voice-preset warm_slower`, and refuse storyteller. FOH tags favour serious, quietly or thoughtful for loss or danger.

**Delayed billing (J7361):** If a take's `billing.settled` is false, run the
GET-only reconciliation command under the same ElevenLabs pool lock:

```bash
desk-lock elevenlabs -- python3 04_Audio/tools/vo_take.py \
  --reconcile-billing --out <voice-folder> --stem <existing-stem>
```

This reads request history only: no recording, Scribe, subscription mutation or
new credit use. It refreshes the original chapter `CALL` receipts and the take.
Pending counters leave the provisional budget in place. Settled counters append
one difference to both ledgers, linked to the original event; the original rows
remain intact. Corrections keep the original spend date, while the voice ledger
also records when settlement was observed. Re-running is safe after interruption
between ledger writes. Conflicting receipt identities fail closed.

A cached retry has zero new TTS spend. To reconcile a previous invocation whose
`TAKE` was superseded by that retry, add `--billing-event <original-ledger-id>`;
its original requests must still be present in the chapter receipts. This updates
`billing_reconciliations` without replacing the current invocation's billing.
New receipts explicitly identify `new_api_calls`, so mixed cached/new takes only
charge the new requests. Legacy all-new takes can be reconciled; legacy mixed
takes lack that allocation and stop rather than guess. Reconciliation is an
explicit follow-up command, not a background polling job.

J7361 interrupted-call recovery: chapter CALL receipts now carry the original
billing allocation, original date and submitted characters before conversion or
Scribe. A retry exports orphaned allocations once before audio processing; an
already-accounted allocation only retries its stable shared-ledger export. The
normal take records only its newly submitted calls. Reconcile an older recovered
allocation with `--billing-event` after the retry produces its TAKE receipt.
Legacy receipts without allocation are not inferred to be new spend.

History reads reject returned history/request identity mismatches. HTTP 401/403,
429 and service failures stop with an actionable error and preserve existing
receipts. HTTP 400/404 mean history is not yet visible: bounded retries leave
billing pending and preserve captured metadata. No automatic polling is added.
