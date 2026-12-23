# J6866 OWB 029 Betelgeuse: private schedule moved to Wed 6 Jan 2027

Chief decision on J6853 (red 7-day lane). GBP 0. Public page never opened.

## 1. Every Orbit upload's live publishAt (Data API, 2026-12-23T10:36:39.970Z, 238 uploads)

- 2026-12-27T18:00:00Z private `oASsmqZfWU4` Uranus Facts: What Knocked This Planet Onto Its Side?
- 2026-12-30T18:00:00Z private `vP1BbqZ_dnM` Betelgeuse Supernova: How Long Does It Have Left?

Nothing else scheduled, so Wed 6 Jan 2027 18:00 London (2027-01-06T18:00:00Z) was free.

## 2. Move (YouTube Data API videos.update part=status, 2026-12-23T10:36:53.281Z)

- Before: {"uploadStatus": "processed", "privacyStatus": "private", "publishAt": "2026-12-30T18:00:00Z", "license": "youtube", "embeddable": true, "publicStatsViewable": true, "madeForKids": false, "selfDeclaredMadeForKids": false}
- Sent: {"privacyStatus": "private", "publishAt": "2027-01-06T18:00:00Z", "license": "youtube", "embeddable": true, "publicStatsViewable": true, "selfDeclaredMadeForKids": false}
- Read-back immediately after the PUT still showed 2026-12-30 (stale); re-read at 2026-12-23T10:36:58Z:
  privacyStatus private, publishAt 2027-01-06T18:00:00Z, license/embeddable/publicStatsViewable/madeForKids unchanged.
- Title, description and thumbnails byte-identical before/after (API). No caption, file or test call made.

## 3. Studio read-back (Orbit Studio, CDP 9223, signed in as UC_esArsDKd3GJvOkeO0DUog)

- Content list 2026-12-23T10:38:40Z: "Betelgeuse Supernova: How Long Does It Have Left?" Scheduled, 6 Jan 2027.
- Edit page 10:38:12Z: Visibility Scheduled; Not made for kids; Altered content Yes; Save disabled (nothing changed in the editor); Experiments panel present.

## 4. Buffer

IG/FB/Threads posts (6b0e71d5cf30ce2bf04cf466, 6b0e71d5d9c179bf3560fce7, 6b0e71d60da1630b29d183f8) are still due 2026-12-30T18:00Z.
`buffer-mirror.ts check --dry-run` (23 Dec) plans edit_post on all three to 2027-01-06T18:00:00.000Z; the daily 07:05 check applies it. Not run live here (outside this brief).

## 5. Checks redated

7-day lane check Wed 30 Dec 2026; 2-day lane check Mon 4 Jan 2027 (scores.json note, status.json next, plan.json).
