# J4755 records repair — ready for elected-Chief review

This branch incorporates PR #1713 head 48fb6c079dcee4b87ffa1e61ee89b6aa933f3866 into current main, retaining its accepted eight-video schedule evidence, live title companion, restored 031 Buffer media and newer J4746 registration. No YouTube or Buffer writes were made by this job.

The fresh owner-authenticated calendar read covered all five uploads pages (234 entries), de-duplicated and supplemented with registry IDs (229 unique IDs queried). Explicit videos.list reads recovered three scheduled Shorts not returned in the initial playlist-only result. All 23 scheduled Shorts and six scheduled longs are recorded in `studio/evidence/J4755_authenticated_calendar.json`. Ordered parent/object checks, package, status and open-Short-job inventories are in `J4755_reservation_calendar.json`. The dated Geminids Thursday slot is an existing exception.

Operative reservations (11:30 London/GMT):

| Job | Planned date | Condition beyond existing gates |
|---|---|---|
| J3066 Pluto opening | 11 Dec 2026 | Two existing scheduled buffers: Gliese 9 Dec and Geminids 10 Dec. Recheck actual airing before upload. |
| J3065 Pluto mountains | 13 Jan 2027 | Clear slot with 18 live-scheduled other-topic Shorts after planned J3066. Recheck full calendar. |
| J2896 Uranus opening | 16 Jan 2027, conditional | Earliest unoccupied slot after its previous 25 Dec proposal. Latest other Uranus is 11 Jan; requires approved-but-unuploaded J3065 on 13 Jan and scheduled Mercury on 15 Jan to actually air. |
| J2895 Uranus landing | 22 Jan 2027, conditional target only | No proven qualifying second Uranus slot exists in the current calendar. 22 Jan is the earliest locked target with room for two buffers after 16 Jan (possible 18/20 Jan); neither buffer is reserved or guaranteed. Without two approved ready other-topic Shorts actually airing, recompute and do not upload for this date. |

All four operative title/body/action instructions supersede their stale dates, while history and approval snapshots stay intact as evidence. All four remain blocked; public-parent hold types, conditions/check dates, Ben approval evidence, due dates and progress are unchanged. Uranus status explicitly retains Ben's long-watch gate. Existing unuploaded manifests remain immutable; the eventual uploader must prepare a new versioned package/dry-run. Reservations grant no upload approval or film-stage PASS. J4749/J4753 remain held.

Removed obsolete 029/034 requests to move holds already moved on main. `studio/plan.json` is unchanged. No master or manifest was rewritten. Existing live schedules win; this repair makes no claim that all existing live spacing passes. Insufficient spacing is recorded in the ordered calendar, rather than silently changing a live schedule.

Validation: all changed JSON parses; STATUS.md regenerated and checked; shared core 63-file check PASS; weekly-public-audit tests 4 PASS; queue test suite PASS; git diff whitespace check PASS. Semantic comparison confirms only the four jobs' title/body/action/history changed, plus J4755 progress records. Protected job fields are unchanged. Reviewed added data for credentials, account/address details and private network information; no secrets or raw Studio exports added. Fresh full-calendar read is a sanitized API subset (IDs/titles/status/dates/durations only).

Next: elected Chief reviews the complete repair, including both conditional Uranus dependencies, at the exact published head and merges if accepted. This worker does not close J4749/J4753 or grant film PASS.
