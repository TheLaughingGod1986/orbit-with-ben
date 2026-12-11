# J5519: withdrawn approval precedence

Dambusters v08 remains NOT approved under ruling 7628111495. No media, listing,
YouTube or social operation was performed. J5504 retains v09 and its independent
review/fresh Ben watch requirement. The original mistaken OK is untouched.

## Root cause and repair

The current-record reproduction returned WW2:014 lane=approved, version=v08,
approved.job=J5515 despite the explicit changes override. build_videos already
loaded overrides; add_asks/add_approved then restored approval. Cancellation could
expose the old board check again when the acknowledgement or card aged out.

Apply explicit changes holds after all ask, approval and upload overlays. Match
both canonical card keys and overlay aliases (including approval-only cards).
Remove the displayed approval, retain the board check as audit evidence, and
expose approvalHold. Actual live/scheduled YouTube metadata remains intact and
uses the delivered lane; it does not manufacture a new delivery approval.
The hold must be explicitly removed before a future actual watch approval can
advance this film; a new OK alone does not silently remove the hold.

Delivery reads overrides from its supplied checkout, rather than the imported
module's checkout. The board audit recognises a revocation hold rather than
reporting the absence of an Approved card as a fault.

## Validation

- Six deterministic regression tests: handled/unhandled board OK; stale
  approved_from; blocked/cancelled and +4/+30 days; overlay-only aliases;
  unaffected approval and explicit hold removal; live/scheduled metadata;
  delivery root isolation; no automatic create/unblock; board audit.
- 107 related tests passed, one optional sparse/live fixture skipped. Command:
  load test_approval_revocation, test_video_tracker, test_board_approved and
  test_listing_deliver with unittest, mocking only uat_outlook.attach_all to avoid
  unrelated Git-history forecast work. Six new tests also pass without that
  outer mock (their fixture explicitly isolates enrichment).
- core_sync.py check: core OK (63 files); git diff --check clean.
- Current queue and saved board checks, using patched code and real records:
  J5515 blocked / cancelled / cancelled+4d / cancelled+30d all return
  WW2:014 lane=changes, approvalHold=WW2:014, and no delivery plan action.
  Only unrelated UAT forecast enrichment and listing readiness were stubbed;
  listing was forced complete to expose any possible create/unblock bypass.
  No fixture changed the actual queue, checks, approvals or dates.

## Remaining protected sequence

J5515 stays blocked until reviewed publication, green PR checks, elected-Chief
merge, and verification that the running checkout uses the corrected code.
Then cancel J5515, retaining its approval/OK history and citing ruling 7628111495.
Never reopen it for delivery. Recheck Chief election before merge/cancellation.

Independent Gemini review was attempted through the installed reviewer CLI.
Automatic approval review rejected that external code review transfer as
unauthorised; it did not run. Local diff review found no blocking defect, but
this is not represented as an independent review. Publication/review handoff
must complete before J5515 can be retired.
