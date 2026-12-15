#!/usr/bin/env python3
"""J5957: polish_gate low-detail floor on every v04 row's source window (prep only; no master, no NAS write).

  python3 jobs/reviews/J5302/v04_enrolment/floor_probe.py --film FILM --prep PREP_DIR --out NEW_SCRATCH_DIR

Renders each v04 row's bare picture piece (the builder's own row functions; no grain, captions, title or audio)
into a fresh scratch dir, then measures EVERY frame of each row at polish_gate's 960x540 analysis size:
luma std, edge density, mean, p95, seams. Floor = polish_gate.STD_FLOOR and EDGE_FLOOR (FAIL only when both are under).
Also runs polish_gate.judge() (mid-frame per row, same as the real gate) on a picture-only scratch concat.
The R03 piece is the prep run's scratch graphic (PREP_DIR/<GRAPHIC_NAME>)."""
import argparse, importlib.util, json, subprocess as sp, sys
from pathlib import Path
import numpy as np

REPO = Path(__file__).resolve().parents[4]
B = next((REPO / '02_Video-Projects').glob('034_*/10_Shorts/short05_pluto_reclassify/_build_034_short05_pluto_reclassify_v04.py'))
spec = importlib.util.spec_from_file_location('b04', B); b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
import polish_gate as pg  # scripts/ is on sys.path via the builder


def gray_frames(mp4):
    raw = sp.run(['ffmpeg', '-v', 'error', '-i', str(mp4), '-vf', f'scale={pg.W}:{pg.H},format=gray', '-f', 'rawvideo', '-'],
                 capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, pg.H, pg.W).astype(np.float32)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--film', type=Path, required=True)
    ap.add_argument('--prep', type=Path, required=True); ap.add_argument('--out', type=Path, required=True)
    a = ap.parse_args()
    film = a.film.resolve(strict=True)
    pool = b.resolve_pool(film); locked = b.verify_locked_inputs(film, pool)
    cuts, _, _ = b.build_exact_contract(film, pool, locked)
    out = b.create_fresh_scratch(a.out, b.protected_paths(film, pool, locked))
    src_probe = b.loop.probe(locked['flyby'])
    _, filters = b.loop.scale_before_crop(b.FRAMING_V2, src_probe['streams'][0], version=2)
    pieces = []
    for i, shot in enumerate(b.SHOT_PLAN):
        k = shot['kind']; p = out / f"piece_{i:02d}_{shot['row']}.mp4"
        if k == 'native_loop_open': b.render_native_loop_piece(locked['flyby'], 22.0, shot['frames'], p, filters)
        elif k == 'native_strip_part1': b.render_r02_strip(locked['flyby'], p)
        elif k == 'teach_kuiper_v04': p = a.prep / b.GRAPHIC_NAME
        elif k == 'still_cover':
            up = b.render_still_cover(shot, p, pool); assert up == cuts[i]['upscale'], (shot['row'], up)
        elif k == 'native_loop_return': b.render_native_loop_piece(locked['flyby'], 21.4, shot['frames'], p, filters)
        else: raise SystemExit(f'unknown kind {k}')
        pieces.append(p)
    rows = []
    for i, (shot, c, p) in enumerate(zip(b.SHOT_PLAN, cuts, pieces)):
        fr = gray_frames(p)
        assert len(fr) == shot['frames'], (shot['row'], len(fr), shot['frames'])
        per = []
        for n, g in enumerate(fr):
            std, edge = float(g.std()), pg.edge_density(g)
            per.append(dict(frame=round(c['timeline_in'] * b.FPS) + n,
                            std=round(std, 2), edge=round(edge, 4), mean=round(float(g.mean()), 2),
                            p95=round(float(np.percentile(g, 95)), 1),
                            floor_fail=bool(std < pg.STD_FLOOR and edge < pg.EDGE_FLOOR)))
        seam_frames = [n for n in range(0, len(fr), 6) if pg.seams(fr[n])]
        worst_std = min(per, key=lambda r: r['std']); worst_edge = min(per, key=lambda r: r['edge'])
        rows.append(dict(row=shot['row'], timeline=[round(c['timeline_in'], 3), round(c['timeline_out'], 3)],
                         frames=len(fr), source=Path(c['source']).name, offset=(c.get('framing') or {}).get('offset'),
                         piece_sha256=b.loop.digest(p),
                         std_min=worst_std['std'], std_min_frame=worst_std['frame'],
                         edge_min=worst_edge['edge'], edge_min_frame=worst_edge['frame'],
                         std_median=round(float(np.median([r['std'] for r in per])), 2),
                         edge_median=round(float(np.median([r['edge'] for r in per])), 4),
                         mean_min=min(r['mean'] for r in per), p95_min=min(r['p95'] for r in per),
                         floor_fail_frames=[r['frame'] for r in per if r['floor_fail']],
                         under_std_min18_frames=sum(r['std'] < pg.STD_MIN for r in per),
                         seam_frames_every6=seam_frames, verdict='FAIL' if any(r['floor_fail'] for r in per) else 'PASS'))
        print(f"{shot['row']:>4} {rows[-1]['timeline']} std_min {worst_std['std']} edge_min {worst_edge['edge']} "
              f"floor_fail_frames {len(rows[-1]['floor_fail_frames'])} {rows[-1]['verdict']}")
    lst = out / 'list.txt'; lst.write_text(''.join(f"file '{p}'\n" for p in pieces))
    pic = out / 'picture_only_probe.mp4'
    sp.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', str(lst), '-c', 'copy', str(pic)], check=True)
    cuts_probe = json.loads(json.dumps(cuts)); cuts_probe[2]['source'] = str(pieces[2])
    judged = pg.judge(pic, cuts_probe, use_jitter=True)
    res = dict(job='J5957', status='PREP PROBE ONLY; bare picture pieces in scratch; NOT a master, not gated',
               floor=dict(std=pg.STD_FLOOR, edge=pg.EDGE_FLOOR, warn_std=pg.STD_MIN),
               every_frame=rows, verdict='FAIL' if any(r['verdict'] == 'FAIL' for r in rows) else 'PASS',
               polish_judge_midframe_picture_only=dict(verdict=judged['verdict'], edge_floor=judged['edge_floor'],
                   failed=judged['failed'], warn=judged['warn'],
                   rows=[{k: r[k] for k in ('row', 't', 'std', 'edge', 'mean', 'p95', 'seams') } | ({'jitter': r['jitter']} if 'jitter' in r else {}) for r in judged['rows']]))
    (out / 'FLOOR_PROBE.json').write_text(json.dumps(res, indent=2) + '\n')
    print('every-frame floor verdict', res['verdict'], '| judge mid-frame', judged['verdict'])


if __name__ == '__main__':
    main()
