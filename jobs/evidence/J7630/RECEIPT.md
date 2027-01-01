# J7630 — HOS 013 (`bJkyjRru668`) Pinned-Question Evidence Reconciliation

**Worker:** `gemini` (specialist worker; Chief is `codex`)  
**Date:** 1 January 2027 (`00:18Z–00:21Z`)  
**Video:** `bJkyjRru668` — *Evolution: The Letter That Forced Darwin to Publish* (History of Science, `UCXp7HkBIl1LgaznXuZHJyRg`)  
**Existing channel comment:** `UgyacSTSqzRidzZgJ2Z4AaABAg` — `Would you have published early, or waited until you had more evidence?`  
**Parent ruling:** J7629 (Chief `codex`, 1 Jan 2027)  
**Spend / public edits:** £0 cash, 0 credits; **zero** Studio writes, **zero** pin/unpin clicks, **zero** duplicate comments, **zero** `/watch` pages opened or played.

---

## Finding: Existing channel comment IS genuinely pinned (no repair needed)

1. **Authoritative public comment metadata (`signed_out_pin.json`):**
   - Signed-out `POST https://www.youtube.com/youtubei/v1/next` (pure JSON metadata API; zero `/watch` page opened, zero `/player` request, zero video playback — same method as `J4754`, `J6092`, `J5526`) confirms on `bJkyjRru668`:
     - `commentId`: `UgyacSTSqzRidzZgJ2Z4AaABAg`
     - `author`: `@HistoryOfScienceYT` (`UCXp7HkBIl1LgaznXuZHJyRg`, `isCreator: true`)
     - `content`: `Would you have published early, or waited until you had more evidence?` (exact match, single comment)
     - `commentViewModel.pinnedText`: **`"Pinned by @HistoryOfScienceYT"`**
   - The same signed-out check confirms `"Pinned by @HistoryOfScienceYT"` on four older pinned HOS control longs: `ETynHpIYLeY` (`UgyzMEsPeE5o06obajJ4AaABAg`), `_C92tIJCk8A` (`Ugx-T9yI9grAGUCYtEd4AaABAg`), `YqCWYlv_LCY` (`UgwITIX3pTdVbC_D20V4AaABAg`), and `VbPubYd6Fbs` (`UgyN-6wKr4EfDkXI1h54AaABAg`).

2. **Why `J6776` and `J7629` appeared to conflict — persistent Studio display/API quirk (`studio_comments_readback.json`):**
   - Reused the open `studio.youtube.com` tab on **CDP 9224** via `cdp_tabs.reuse_page` and verified it is signed into HOS (`UCXp7HkBIl1LgaznXuZHJyRg`, `@HistoryOfScienceYT`). Confirmed CDP 9222 holds a different channel (`ek9F61FVYqY`), explaining why previous HOS Studio workers used 9224 instead of the brief's 9222.
   - Reloaded `/video/bJkyjRru668/comments` and cleared `Response status: Unresponded`. Studio's `POST /youtubei/v1/comment/get_comments?alt=json` returns single comment `UgyacSTSqzRidzZgJ2Z4AaABAg` with:
     - `pinnedCommentBadge`: `null`
     - `renderingPriority`: `"RENDERING_PRIORITY_UNKNOWN"`
     - `actionMenu`: `["Pin", "Brainstorm video ideas", "Find similar comments", "Edit", "Delete"]`
   - Read-only control checks in the same HOS Studio session on **genuinely pinned** older HOS longs `ETynHpIYLeY` (1 month old) and `_C92tIJCk8A` (3 months old) returned the **exact same** Studio `get_comments` payload (`pinnedCommentBadge: null`, `renderingPriority: "RENDERING_PRIORITY_UNKNOWN"`, `"Pin"` menu item instead of `"Unpin"`).
   - **Explanation:** YouTube Studio's `get_comments` video-comments list on this channel omits `pinnedCommentBadge` and renders `"Pin"` even for comments that are genuinely pinned server-side (matching the OWB control finding on `rVqgtkBV3jc` and `jaAIgi5WuSM` in `J7279`/`J7281`). Therefore, `J6776`'s `perform_comment_action` receipt (`HTTP 200`, `STATUS_SUCCEEDED`, `FEEDBACK_PIN`, `RENDERING_PRIORITY_PINNED_COMMENT`) did persist server-side, and `J7629`'s `--pinned no` was a false positive caused by Studio's `/comments` list omission.

3. **Unchanged listing & post-Studio audit (`studio_edit_readback.json`):**
   - Because `UgyacSTSqzRidzZgJ2Z4AaABAg` is already genuinely pinned, no pin action, unpin toggle, duplicate comment, or edit was executed.
   - Read-only `/video/bJkyjRru668/edit` (`get_creator_videos`) confirms:
     - `channelId`: `UCXp7HkBIl1LgaznXuZHJyRg`
     - `title`: `Evolution: The Letter That Forced Darwin to Publish`
     - `description`: 2,278 chars, SHA-256 `e3e1b46f504cdbae5258d68f561fb6f1f871722cd2a2e09a55d96c4dae330852` (unchanged)
     - `privacy`: `VIDEO_PRIVACY_PUBLIC`, `status`: `VIDEO_STATUS_PROCESSED`, `timePublishedSeconds`: `1798740017`, `scheduledPublishingDetails`: `null`
     - `mfkSettings`: `VIDEO_MADE_FOR_KIDS_NOT_MFK`, `alteredContentSettings`: `VIDEO_HAS_ALTERED_CONTENT_YES`, `paidProductPlacement`: `VIDEO_PAID_PRODUCT_PLACEMENT_NO`
     - `videoCreatorExperiment`: `experimentId: 1`, `CREATOR_EXPERIMENT_STATE_STARTED` (`1798740021`), 2 thumbnail arms (`hasThumbnails: true, hasTitles: false`), `NOT_ENOUGH_DATA` — untouched
     - `Save` button disabled (`true`).
   - Post-Studio `npm run channel:audit` in HOS `07_Content-Ops`:
     ```text
     PASS  long  bJkyjRru668  public  Evolution: The Letter That Forced Darwin to Publish
     93 videos, 0 errors.
     ```
   - Local Mini screenshots and full XHR captures saved under `/Users/benjaminoats/_desk/J7630/`.

4. **Records & boundaries:**
   - Recorded resolution note in `05_Analytics/hos/launch/bJkyjRru668.json` via `launch_check.py note` while preserving the historical 6-hour reading (`"pinned": false`) untouched.
   - `J7629` remains held for Chief (`codex`) disposition.
   - `J6773` retains the 48-hour launch read at `2027-01-02T18:10Z` (not duplicated or moved).
   - No packaging decision made from zero impressions.
