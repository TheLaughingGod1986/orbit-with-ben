"""Sample the proposed v03 seam recipe. No master render or enrollment.

Usage: python3 jobs/reviews/J5302/recipe_preflight.py --film FILM --out NEW_DIR
NEW_DIR must not exist. Only bounded opening/return samples are encoded there.
The production builder must use this exact recipe, without inherited PIL grading.
"""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'scripts'))
import terminal_loop as loop

FRAMING = {
    'operations': [
        {'op': 'scale', 'width': 3456, 'height': 1944, 'interpolation': 'lanczos'},
        {'op': 'crop', 'x': 1180, 'y': 12, 'width': 1080, 'height': 1920},
        {'op': 'setsar', 'num': 1, 'den': 1},
        {'op': 'fps', 'num': 30, 'den': 1},
    ],
    'output': [1080, 1920],
    'portrait_width': 'exact',
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--film', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    film = args.film.resolve(strict=True)
    pool = json.loads((film / '07_Edit-Project/HARVEST_POOL_v01.json').read_text())
    assets = [a for a in pool['assets'] if 'Pluto_Flyby_14' in a['local_path']]
    assert len(assets) == 1, 'source must be unambiguous'
    source = Path(assets[0]['local_path']).resolve(strict=True)
    assert source.is_relative_to(film), 'source must be in this working film'
    source_probe = loop.probe(source)
    stream = source_probe['streams'][0]
    _, filters = loop.scale_before_crop(FRAMING, stream, version=2)
    assert source_probe['format'] and float(source_probe['format']['duration']) > 44
    exp = film / '10_Shorts/short05_pluto_reclassify/06_Final-Exports/v02'
    vo = exp / '034_short05_pluto_reclassify_v02_stem_vo.wav'
    words = exp / '034_short05_pluto_reclassify_v02_words.json'
    assert loop.digest(vo) == '259ecfd7515367ac6812d140195d0cbf36082fa925fd4dd226358559461353fb'
    assert loop.digest(words) == '5300ad6c02995144663bc12d14b5ad1bf1c81043a65470b684779b5bba1b8941'
    alignment = json.loads(words.read_text())
    last_word = float(alignment['words'][-1]['end'])
    assert last_word == 22.94 and last_word < 692 / 30
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=False)
    samples = []
    # Sampling only: no hook, captions, sound, body shots or claimed final master.
    for name, offset, count in [('opening', 22.0, 74), ('return', 21.4, 18)]:
        dest = out / (name + '.mp4')
        subprocess.run(['ffmpeg', '-nostdin', '-n', '-v', 'error', '-ss', str(offset),
                        '-i', str(source), '-vf', ','.join(filters), '-frames:v', str(count),
                        '-an', '-c:v', 'libx264', '-preset', 'fast', '-crf', '15',
                        '-pix_fmt', 'yuv420p', str(dest)], check=True, timeout=120)
        p = loop.probe(dest)
        assert p['streams'][0]['sample_aspect_ratio'] == '1:1'
        assert p['streams'][0]['avg_frame_rate'] == '30/1'
        assert abs(float(p['format']['duration']) - count / 30) < .002
        comparisons = []
        for t in [0.0, count / 30 - 1 / 25]:
            expected = loop.frame(source, offset + t, recipe=filters)
            actual = loop.frame(dest, t)
            mae = sum(abs(a - b) for a, b in zip(expected, actual)) / len(actual)
            comparisons.append({'sample_s': t, 'mae': round(mae, 4),
                                'source_sample_sha256': hashlib.sha256(expected).hexdigest(),
                                'near_black_fraction': round(sum(v < 34 for v in actual) / len(actual), 4)})
            assert mae <= 8, 'unchanged correspondence threshold exceeded'
        samples.append({'sample': name, 'offset': offset, 'frames': count,
                        'sha256': loop.digest(dest), 'comparisons': comparisons})
    result = {'status': 'RECIPE SAMPLES ONLY; NOT ENROLLED OR APPROVED',
              'source': source.name, 'source_sha256': loop.digest(source),
              'probe': source_probe, 'framing_version': 2, 'framing': FRAMING,
              'vo_sha256': loop.digest(vo), 'words_sha256': loop.digest(words),
              'last_vo_word': last_word, 'samples': samples,
              'pending': ['Complete portable builder and exact full cuts list',
                          'Independent exact-cut duration enrollment review and merge',
                          'New master, seven unchanged gates and independent media review']}
    (out / 'RECIPE_SAMPLES.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
