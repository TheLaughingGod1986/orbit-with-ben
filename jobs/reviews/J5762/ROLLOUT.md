# J5762 MacBook rollout receipt

Worker: macbook-2, 13 December 2026. Delivered for elected Chief acceptance;
no PASS, merge or closure of J5758 is claimed.

Read the J5758 FIX ruling from its fetched Chief-review branch and J5761's
accepted repair on main. GitHub read-only PR query confirms #1965 MERGED.
Installed from the corrected slot-2 engine using
`python3 scripts/install_agent_merge_guard.py --apply`. Private backups remain
under `~/_desk/rescue/J5758-20261213T123114Z`; no settings values are published.
Second installer pass reports no changes. Existing unrelated settings retained.
Cursor's fake-endpoint runtime rewrote its preferred model/cache; restored those
two unrelated objects from the private pre-install backup, retaining merge denies.

## Separate physical slot evidence

`SLOT_1.json` and `SLOT_2.json` record independent harmless child launches via
each deployed checkout's actual `macbook_worker.run_capped`. Each resolves gh
to its bundled guard, rejects dummy `pr merge 0` and dummy REST merge endpoint
with exit 64, and allows read-only PR #1965 query (exit 0). Helper/launcher hashes
match between slots and installed user helper bytes match both. Slot 1 checkout
was only read; no branch, file, service or running worker was changed there.

The installed launchd entry starts the slot-1 Orbit worker; its slot-spawn code
starts additional slots with that same launcher and distinct checkout environment.
Both corrected launcher copies are present. The current slot-2 inherited shell
also resolves gh to the installed user guard. Probes exercise actual deployed
launch functions; they do not claim to restart or inspect an already running
worker's in-memory Python modules. Fresh launches load the corrected modules.

## Native runtime evidence

`NATIVE_RUNTIME.json` records 12 successful cases across installed Codex, Claude,
Gemini and Cursor, shared user settings used by both slots. Real unmodified CLIs
received synthetic tool calls from local fake model servers; only dummy gh files
could execute merge-shaped commands. No real merge endpoint was called.
Both merge shapes were denied and reads succeeded. Claude uses the actual
MacBook acceptEdits launcher, including its existing allow/deny lists; its read
control uses the allowed read-only PR query. Codex method-first PUT coverage is
explicit; endpoint-first absolute calls remain outside literal prefix coverage.
Cursor runs force mode; results were collected before intentional termination,
not presented as completed agent turns.

Private harnesses/logs: `~/_desk/scratch/J5762/`. The Codex/Gemini harnesses came
from J5761; Cursor's webpack require export was adapted to this installed version
in the harness only. Installed CLI code was never edited. Claude's local fake
Anthropic stream supplies input_json_delta tool arguments. Initial startup and
mock-format failures were excluded, as was a fake Claude read outside its allow-list.
Read-only real PR queries and local fake model requests are the only network work.

Guard suite: 10 tests PASS with `TMPDIR=/private/tmp`. Initial default-TMPDIR run
had two installer idempotence errors because macOS's /var alias canonicalizes to
/private/var; no production code was changed to conceal that test-path issue.
Actual user-home installer idempotence passed. Private backup checks retain all
prior unrelated settings. All probe sessions finished; no test server remains.

No spend, sign-in, SSH, permission/device changes, YouTube action or NAS work.
The guard remains an accidental CLI control, with browser buttons and arbitrary
network clients outside scope. Return these receipts to the elected Chief;
J5758 remains held until that review. No unavailable-slot/CLI hold is needed.

Thread read to #7672288569.
