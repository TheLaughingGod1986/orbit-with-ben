"""Read-only check of J7270 constraints after the recorded J7073 trim."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
SOURCE = ROOT / '02_Video-Projects/029_Is-Betelgeuse-About-To-Explode/07_Edit-Project/full_rough_v03b_pack/cuts_v03b.json'
rows = json.loads(SOURCE.read_text())
trimmed = []
for row in rows:
    for lo, hi, shift in [(0, 22, 0), (37.3, float('inf'), 15.3)]:
        start, end = max(row['timeline_in'], lo), min(row['timeline_out'], hi)
        if end > start:
            trimmed.append(dict(row, timeline_in=round(start-shift, 3), timeline_out=round(end-shift, 3)))
long_holds = [r for r in trimmed if round(r['timeline_out']-r['timeline_in'], 3) > 12]
repeats, previous = [], {}
for row in trimmed:
    old = previous.get(row['source'])
    if row['kind'] == 'still' and old:
        gap = round(row['timeline_in']-old['timeline_out'], 3)
        if 0.001 < gap < 60:
            repeats.append({'source': row['source'], 'previous_start': old['timeline_in'], 'previous_end': old['timeline_out'], 'next_start': row['timeline_in'], 'next_end': row['timeline_out'], 'gap_s': gap})
    previous[row['source']] = row
result = {'basis': str(SOURCE.relative_to(ROOT)), 'trim_removed_s': [22, 37.3], 'changed_opening_end_s': 6.12, 'long_holds': long_holds, 'photo_repeats_under_60_s': repeats, 'verdict': 'BASELINE ONLY: Claude clarified 28 December 00:50Z that these unchanged later stretches remain as approved; do not change them in J7270'}
HERE = Path(__file__).resolve().parent
(HERE / 'scope_check.json').write_text(json.dumps(result, indent=2)+'\n')
(HERE / 'existing_trim_cut_list.json').write_text(json.dumps(trimmed, indent=2)+'\n')
print(f'{len(long_holds)} holds over 12 s; {len(repeats)} nonconsecutive photo repeats under 60 s')
