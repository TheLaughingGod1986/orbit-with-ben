"""Reproduce J5364's text-only parity/timing checks; no media or network access."""
from collections import Counter
from fractions import Fraction
from pathlib import Path
import hashlib
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[3]
FILM = Path(sys.argv[1])
OUT = Path(__file__).resolve().parent


def run():
    script = (FILM / '01_Script/SCRIPT.md').read_text()
    narration = (FILM / '01_Script/NARRATION_v05.txt').read_text()
    previous = (FILM / '01_Script/NARRATION_v04.txt').read_text()
    paragraphs = narration.strip().split('\n\n')
    spoken = script.split('## Cold Open', 1)[1].split('## Timed Picture Beat Table', 1)[0]
    extracted = [part.strip().replace('*', '') for part in spoken.split('\n\n')
                 if part.strip() and not part.lstrip().startswith(('[VISUAL:', '#', '---'))]
    rows = []
    for line in script.splitlines():
        if re.match(r'\| B\d', line):
            cells = [cell.strip() for cell in line.strip('|').split('|')]
            rows.append(dict(beat=cells[0], paragraph=int(cells[1][1:]),
                             start=cells[2], end=cells[3], printed_duration=cells[4],
                             kind=cells[5], asset=cells[6].strip('`'), claim=cells[7]))
    counts = Counter(row['paragraph'] for row in rows)
    hashes = {name: hashlib.sha256((FILM / name).read_bytes()).hexdigest()
              for name in ['01_Script/NARRATION_v05.txt', '01_Script/SCRIPT.md',
                           '01_Script/SOURCES.md', 'PACKAGING.md', 'status.json',
                           '03_Picture/ARCHIVE_PROVENANCE.md']}
    result = dict(input_sha256=hashes, paragraphs=len(paragraphs),
                  parity_after_removing_markdown_emphasis=extracted == paragraphs,
                  words=len(narration.split()), raw_characters=len(narration),
                  stripped_characters=len(narration.strip()),
                  changed_paragraphs=[i for i, (a, b) in enumerate(zip(
                      previous.strip().split('\n\n'), paragraphs), 1) if a != b],
                  rows=len(rows), row_types=dict(Counter(row['kind'] for row in rows)),
                  distinct_archive_ids=len({r['asset'] for r in rows if r['kind'] == 'Archive'}),
                  inline_cues=len(re.findall(r'^\[VISUAL:', script, re.M)), rates={})
    for rate in (128, 135, 150):
        time = Fraction(0)
        archive = Fraction(0)
        opening_code = Fraction(0)
        last = {}
        gaps = []
        schedule = []
        paragraph_starts = {}
        printed_mismatches = []
        for row in rows:
            p = row['paragraph']
            paragraph_duration = Fraction(len(paragraphs[p-1].split()) * 60, rate)
            duration = paragraph_duration / counts[p]
            if row['beat'] == 'B004':
                duration = Fraction(5 * 135, rate)
            elif row['beat'] == 'B005':
                duration = paragraph_duration - Fraction(5 * 135, rate)
            start = time
            time += duration
            paragraph_starts.setdefault(p, start)
            if row['kind'] == 'Archive':
                archive += duration
                if row['asset'] in last:
                    end, beat = last[row['asset']]
                    gaps.append((start-end, beat, row['beat'], row['asset']))
                last[row['asset']] = (time, row['beat'])
            else:
                opening_code += max(Fraction(0), min(time, 60)-min(start, 60))
            schedule.append(dict(beat=row['beat'], start_s=float(start),
                                 end_s=float(time), duration_s=float(duration)))
            if rate == 135:
                def stamp(value):
                    seconds = int(value)
                    return f'{seconds//60}:{seconds%60:02d}'
                if (row['start'], row['end']) != (stamp(start), stamp(time)):
                    printed_mismatches.append(dict(beat=row['beat'],
                        printed=[row['start'], row['end']], exact_floor=[stamp(start), stamp(time)]))
        gap, first, second, asset = min(gaps)
        maximum = max(r['duration_s'] for r in schedule)
        result['rates'][rate] = dict(runtime_s=float(time), max_hold_s=maximum,
            first_minute_code_s=float(opening_code), archive_percent=float(100*archive/time),
            minimum_same_id_end_to_start_gap_s=float(gap), closest_repeat=[first, second, asset],
            bounds_met=maximum <= 12 and opening_code <= 8 and archive/time >= Fraction(1,2) and gap >= 60,
            chapter_start_s={p:float(paragraph_starts[p]) for p in (4,13,20,29,36,46)},
            printed_timestamp_mismatches=printed_mismatches, schedule=schedule)
    (OUT / 'MECHANICAL_AUDIT.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k != 'rates'}, indent=2))
    for rate, data in result['rates'].items():
        print(rate, json.dumps({k:v for k,v in data.items() if k != 'schedule'}))


if __name__ == '__main__':
    run()
