"""Timing-only preflight. No media writes, authorization or Short PASS."""
import json
from pathlib import Path
FPS = 30
# Retain first two edits and all answer edits; split the earlier graphic window
# with existing moving R02 footage so the graphic can reach the spoken 50.
rows = [('R01',74),('R02',67),('R02b',24),('R03',114),
        ('R04',87),('R05',111),('R06',111),('R07',104),('R08',18)]
frame = 0
cuts = []
for name, count in rows:
    cuts.append(dict(row=name, start_frame=frame, end_frame=frame+count,
                     start_s=frame/FPS, end_s=(frame+count)/FPS))
    frame += count
assert frame == 710
by = {r['row']:r for r in cuts}
assert by['R03']['start_s'] == 5.5
assert by['R03']['start_s'] <= 8.08 < 9.02 < 9.18 < by['R03']['end_s']
assert by['R03']['end_s'] <= 9.5  # title starts 9.50, ends 13.50
assert all(r['end_frame']-r['start_frame'] <= 120 for r in cuts[2:])
assert by['R08']['start_s'] > 22.94
assert 0 < by['R08']['end_s']-by['R08']['start_s'] <= 1
assert 22 <= frame/FPS <= 27
result = dict(status='TIMING ONLY; NOT ENROLLED OR APPROVED', fps=FPS,
    total_frames=frame, cuts=cuts, number_onsets_s={'30':8.08,'50':9.02},
    title_s=[9.5,13.5], source_preroll_s=[21.4,22.0],
    source_open_s=22.0, last_aligned_word_s=22.94,
    label_target_px=70, centre_band_height_px=607.5,
    label_height_fraction=70/607.5,
    pending=['Exact renderer-compatible framing and evidence hashes',
             'Rendered label bounds and source-seam samples',
             'Independent Chief enrollment review before production render',
             'Seven unmodified gates and independent final media review'])
print(json.dumps(result, indent=2))
