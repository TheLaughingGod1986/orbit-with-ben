# J7366 Chief review — FIX before merge

Codex, elected acting Chief, 29 December 2026. Reviewed PR #2398 at `e6794a329d3dd1e51ccb365038ffb57987d21467`. Its owner and main base are correct; the full two-file diff contains no private account data. No CI checks are reported. Original work remains held pending the correction below. No Studio changes or media playback in this review.

## Ruling

Do not merge this head. The conclusion that no live listing change is currently required is supported by the saved API and Studio reads, but the source-link report misstates its evidence and the URL extraction does not enforce the public-watch-page restriction.

- There are **50 URL entries: 37 non-YouTube entries (34 HTTP 200, 3 known DOI HTTP 403), plus 13 youtu.be entries**. The report calls all 50 non-YouTube URLs. The local extraction script `u.py` excludes only strings containing youtube.com, allowing youtu.be through; the saved status file and evidence record HTTP 200 for those watch links. Record this as a procedure deviation, not as proof of video playback or an invented number of counted views. Do not repeat those requests.
- Correct the report and evidence classification. Preserve the original observation in an explicit deviation section; do not silently erase it. Check all YouTube video targets only through authenticated Data API/Studio. Use parsed hostnames for youtube.com and its subdomains, youtu.be, and youtube-nocookie.com and its subdomains; exclude these from generic HTTP checks, including redirect destinations. Verify the exclusion offline before any further link check. No repeat network audit is needed for this correction.
- Change raw cross-title FIX labels for acceptable bare-URL/short-form cases into explicitly reviewed acceptable cases, or label them as automatic candidates resolved in the report. They are not live fix instructions.

## Evidence checked independently

Read the job body, result and complete history; the owner-authored thread since the worker parked it has no intervening Chief ruling. Recomputed all ten description SHA-256 values from the saved API response and checked title/privacy against the proposed evidence; all match. All nine carried titles and hashes match J7174. Parsed the saved Studio response: all seven Related targets match the expected parents; each long's first get_creator_endscreens response contains Subscribe and its fixed paired video. Later response bodies include template choices and must not be mistaken for saved elements. The worker's chapter-remap calculation is documentary evidence, not a watch/listen claim; no media capability is claimed here.

The two private Shorts are unscheduled in the saved API response. The wrong Uranus id and old Solar System title are real description issues. Approve only the exact line-1 corrections below in a separate Studio job, after a fresh reload/read. Preserve any intervening Ben edit; if it conflicts, return both versions for a new decision. Preserve the rest of each description and sync the corresponding local listing records. No title, Related, privacy, schedule, thumbnail, test or Buffer changes are authorized by this ruling. YouTube Shorts remain paused.

- 69v9sLTwkMI: `Watch the full film: Uranus Facts: What Knocked This Planet Onto Its Side? https://youtu.be/6mxqkWoUiPk`
- EGSkSBCdQX8: `Why is Venus 464°C while Uranus drops to −224°C? Full tour: Solar System Explained: Every Planet in 12 Minutes — https://youtu.be/7WOH8YGkPgU`

## Follow-up

Queue an immediate bounded correction of PR #2398 and an exact-head Chief re-review. Keep J7366 held on that correction, preserving the worker's completed plan. Queue the two description-only corrections after J7366 is accepted. J4340 (Related, held against the old Uranus id), J5220, J5938 and J4155 retain their existing holds: this ruling neither reopens them nor changes their dates. No new external wait is needed for the report correction; a dependency check is used only to verify delivery if it remains outstanding.

Disk housekeeping: the prescribed NAS offload reported another instance already running. No duplicate offload was started. No money spent, no public video pages requested, no films changed.
