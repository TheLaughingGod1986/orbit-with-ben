# J6161 TRIALS: GPT 6.3 (gpt-6.3-astra) audio and video through codex-cli 0.178.0

Producer and grader: claudecode (Mini), 16 Dec 2026. Codex did not grade its own test. Spend: plan usage only.

## Route

`codex exec -i` takes images only in 0.178.0 (`codex exec --help`). The app server's UserInput types are `text, image, localImage, audio, localAudio, skill, mention` (`codex app-server generate-json-schema`): still no `localVideo`. So `capability_probe.codex_runner` now starts `codex app-server --stdio`, opens one fresh ephemeral thread on `gpt-6.3-astra` (`CODEX_PROBE_MODEL` overrides) with sandbox read-only and approvals `never`, and sends the question plus the clip as `{type: localAudio, path}`. The mp4 goes as `{type: localVideo, path}`; 0.178.0 refuses it (RPC -32600), which is recorded as an error. No frames were substituted. Any tool item (commandExecution etc.) or any error fails the round.

## 1. Relay probe, 8 rounds, fresh random clips each round (`trials8.json`)

| # | at (UTC) | phrase said | transcript returned | match | audio | video truth | video answer / error |
|---|---|---|---|---|---|---|---|
| 1 | 2026-12-16T17:06:20Z | The woollen pebble borrowed eleven ladders beside the amber lighthouse. | The woollen pebble borrowed eleven ladders beside the amber lighthouse. | 1.00 | PASS | left_to_right yellow>green>blue | none; RPC -32600: Invalid request: unknown variant `localVideo` |
| 2 | 2026-12-16T17:06:25Z | The copper ladder folded three ladders beside the violet windmill. | The copper ladder folded three ladders beside the violet windmill. | 1.00 | PASS | left_to_right green>yellow>blue | none; RPC -32600: Invalid request: unknown variant `localVideo` |
| 3 | 2026-12-16T17:06:32Z | The hollow lantern painted forty compasss beside the woollen canal. | The hollow lantern painted forty compass beside the woolen canal. | 0.98 | PASS | left_to_right yellow>red>green | none; RPC -32600: Invalid request: unknown variant `localVideo` |
| 4 | 2026-12-16T17:06:37Z | The quiet button borrowed twelve lanterns beside the copper windmill. | The quiet button borrowed twelve lanterns beside the copper windmill. | 1.00 | PASS | right_to_left blue>green>yellow | none; RPC -32600: Invalid request: unknown variant `localVideo` |
| 5 | 2026-12-16T17:06:43Z | The hollow ladder counted seven pebbles beside the copper bakery. | The hollow ladder counted seven pebbles beside the copper bakery. | 1.00 | PASS | left_to_right yellow>blue>red | none; RPC -32600: Invalid request: unknown variant `localVideo` |
| 6 | 2026-12-16T17:06:49Z | The amber teapot buried eleven orchards beside the violet canal. | The amber teapot buried eleven orchards beside the violet canal. | 1.00 | PASS | left_to_right yellow>blue>red | none; RPC -32600: Invalid request: unknown variant `localVideo` |
| 7 | 2026-12-16T17:06:53Z | The crooked button borrowed three teapots beside the amber canal. | The crooked button borrowed three teapots beside the amber canal. | 1.00 | PASS | right_to_left red>blue>yellow | none; RPC -32600: Invalid request: unknown variant `localVideo` |
| 8 | 2026-12-16T17:06:59Z | The hollow ladder buried seven orchards beside the hollow bakery. | The hollow ladder buried seven orchards beside the hollow bakery. | 1.00 | PASS | right_to_left red>blue>green | none; RPC -32600: Invalid request: unknown variant `localVideo` |

**Audio 8/8. Video 0/8**: every mp4 attach refused before inference: `unknown variant localVideo, expected one of text, image, localImage, audio, localAudio, skill, mention`. No tool use in any round. Round 3's 0.98 is the probe's own plural 'compasss' vs the model's 'compass' plus 'woolen'.

## 2. Strict rounds on locked studio audio (`strict3.json`, sealed answers in `strict_sealed/`)

Clips: the three 026 Nearest Star Short VO locks (`*_vo_v01_LOCK.mp3`, OWB UAT iCloud copies, durations 24.48 / 21.60 / 20.64 s match `SCRIBE_LOCK_v02.json`; sha256 in each sealed file), copied as a neutral `clip.mp3` into an empty folder. Before each call the script sealed: Scribe's text, three randomly chosen once-only words with their Scribe start times, and the longest pause from `SCRIBE_LOCK_v02.json` `silences_-38dB`. The model got only the clip and a question naming the three words. Limit 0.5 s for every time.

| Short | word start errors (s) | longest pause truth | answer | start / end error (s) | word differences vs Scribe | auto grade |
|---|---|---|---|---|---|---|
| mon16_cant_see_nearest_star | tonight 0.04, small 0.16, still 0.24 | 19.41-20.95 | 19.42-20.88 | 0.008 / 0.068 | none | PASS |
| wed18_robot_reach_nearest_star | solar 0.08, system 0.04, reach 0.28 | 6.98-8.00 | 7.04-7.92 | 0.061 / 0.077 | Scribe '17 kilometers' / model 'seventeen kilometres'; Scribe '75 000' / model 'seventy five thousand' | FAIL |
| fri20_grapefruit_cherry | pinhead 0.06, four 0.12, past 0.02 | 16.19-17.42 | 16.32-17.36 | 0.133 / 0.063 | Scribe 'meters' / model 'metres'; Scribe 'kilometers' / model 'kilometres' | FAIL |

Transcripts returned:

- mon16_cant_see_nearest_star: "The nearest star to the sun is out there tonight. You can't see it. It's called Proxima Centauri, a small red dwarf. It gives out less than one percent of the sun's light. Its light still takes more than four years to reach you. The full film. How far is the nearest star?"
- wed18_robot_reach_nearest_star: "Our fastest robot leaving the solar system is Voyager One. Could a robot like it reach the nearest star? Voyager moves seventeen kilometres every second. At that speed, the trip would take about seventy-five thousand years. And Voyager isn't even heading that way. The full film, How Far Is the Nearest Star"
- fri20_grapefruit_cherry: "Shrink the sun to the size of a grapefruit. Earth is a pinhead fifteen metres away. The nearest star becomes a cherry. Where is it? About four thousand kilometres away. Put the grapefruit in London, and the cherry is past Cairo. The full film, How Far Is the Nearest Star?"

**Timing: 3/3** (15 of 15 times within 0.5 s; worst 0.28 s, 'reach' in wed18). **Words:** mon16 exact. wed18 and fri20 fail the script's automatic word check only on number spelling (Scribe '17', '75 000'; model 'seventeen', 'seventy five thousand') and US/UK spelling (Scribe 'kilometers'/'meters'; model 'kilometres'/'metres'). The locked scripts (`*_vo_v01.txt`) say 'seventeen kilometres', 'fifteen metres', 'thousand kilometres': the model's words match the spoken script; the studio's own SCRIBE_LOCK treated number spellings as equal (`mismatches_number_spelling_only`). My pre-run normaliser only covered numbers 0-12 and '%', so the automatic grade is 1/3; on the same spelling-equivalence the studio applies, 3/3. Whether that counts as the brief's 3/3 strict is the Chief's call.

Attempt 1 of the strict rounds (`strict3_attempt1_parser_bug.json`, sealed files in `strict_sealed/attempt1_void/`) is void: my runner parsed the innermost JSON object of the nested answer, so only the pause object was kept. The pause answers it did keep were all within 0.14 s. Fixed in the runner (whole reply parsed first) with a test; the three rounds above are fresh calls with fresh sealed targets.

## 3. Result for the relay

- audio_input: 8/8 relay probe; strict timing 3/3; strict words 1/3 automatic, 3/3 by spelling-equivalence. Parked for the Chief.
- moving_video_input: 0/8, refused by the CLI protocol (no localVideo in 0.178.0). Not proven; no frames substituted.
- Nothing recorded by hand. The relay records whatever its own probe shows once this is merged (the new runner gives codex audio_input on every passing round).

