import hashlib, json, pathlib, subprocess

C = json.load(open("curves8_2026-12-05.json"))
L = {r["id"]: r for r in json.load(open("lab_rows.json"))}
cuts = {}
for line in open("cuts.tsv"):
    parts = line.rstrip("\n").split("\t")
    cuts[parts[0]] = (parts[1], parts[2], parts[3])


# J4857 rev3 (Chief FIX on a8d3a45700): an "exact tie" is an interval whose rounded drop equals the
# maximum exactly. Intervals within NEAR_TOL (0.0002 ratio = 0.02 pp) but below the maximum are
# reported separately as near-ties, never as exact ties. Raw API rows are not changed.
NEAR_TOL = 0.0002


def stayed_grade(views, x):
    if views < 100:
        return "too few (<100 views)"
    return "PASS" if x >= 60 else ("WATCH" if x >= 45 else "MISS")


def viewed_grade(views, x):
    if views < 100:
        return "too few (<100 views)"
    if x >= 100:
        return "LOOP"
    return "PASS" if x >= 70 else ("WATCH" if x >= 50 else "MISS")


out = []
for v in C["ids"]:
    rows = C["curves"][v]["rows"]
    fp, exp_sha, receipt = cuts[v]
    measured_sha = hashlib.sha256(pathlib.Path(fp).read_bytes()).hexdigest()
    assert measured_sha == exp_sha, f"SHA mismatch for {v}: {measured_sha} != {exp_sha}"
    dur = float(
        subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", fp]
        )
    )
    # All 99 single-step intervals (0.01->0.02 .. 0.99->1.00)
    d1 = [
        (round(rows[i - 1][1] - rows[i][1], 4), rows[i - 1][0], rows[i][0], rows[i - 1][1], rows[i][1])
        for i in range(1, len(rows))
    ]
    max1 = max(x[0] for x in d1)
    ties1 = [
        dict(
            from_ratio=r0,
            to_ratio=r1,
            from_s=round(r0 * dur, 2),
            to_s=round(r1 * dur, 2),
            drop_ratio=d,
            from_pct=round(w0 * 100, 2),
            to_pct=round(w1 * 100, 2),
        )
        for d, r0, r1, w0, w1 in d1
        if abs(d - max1) <= NEAR_TOL
    ]
    exact1 = [t for t in ties1 if t["drop_ratio"] == max1]
    near1 = [t for t in ties1 if t["drop_ratio"] != max1]
    d5 = [
        (round(rows[i - 5][1] - rows[i][1], 4), rows[i - 5][0], rows[i][0], rows[i - 5][1], rows[i][1])
        for i in range(5, len(rows))
    ]
    max5 = max(x[0] for x in d5)
    ties5 = [
        dict(
            from_ratio=r0,
            to_ratio=r1,
            from_s=round(r0 * dur, 2),
            to_s=round(r1 * dur, 2),
            drop_ratio=d,
            from_pct=round(w0 * 100, 2),
            to_pct=round(w1 * 100, 2),
        )
        for d, r0, r1, w0, w1 in d5
        if abs(d - max5) <= NEAR_TOL
    ]
    exact5 = [t for t in ties5 if t["drop_ratio"] == max5]
    near5 = [t for t in ties5 if t["drop_ratio"] != max5]
    b = C["basic"][v]["rows"][0]
    s = L[v]["studio"]
    out.append(
        dict(
            id=v,
            title=L[v]["title"],
            published=L[v]["published"],
            exact_duration_s=round(dur, 3),
            api_length_s_raw=L[v]["length_s"],
            sha256_verified=measured_sha,
            receipt_ref=receipt,
            api_basic_raw=dict(
                zip(["views", "averageViewDuration", "averageViewPercentage", "subscribersGained"], b)
            ),
            studio_0707Z=s,
            stayed_grade=stayed_grade(s["views"], s["stayedToWatch"]),
            viewed_grade=viewed_grade(s["views"], s["avgViewPct"]),
            steepest_1bkt_max_pp=round(max1 * 100, 2),
            steepest_1bkt_exact_ties=exact1,
            steepest_1bkt_near_ties_within_0_02pp=near1,
            steepest_5bkt_max_pp=round(max5 * 100, 2),
            steepest_5bkt_exact_ties=exact5,
            steepest_5bkt_near_ties_within_0_02pp=near5,
            first_point=rows[0],
            last_point=rows[-1],
            sample_note="too few (<100 views)" if s["views"] < 100 else "",
        )
    )
    print(
        f"{v} dur={dur:.3f}s sha_ok=True v={s['views']} stayed={s['stayedToWatch']}%({out[-1]['stayed_grade']}) "
        f"apv={s['avgViewPct']}%({out[-1]['viewed_grade']}) 1bkt=-{max1*100:.2f}pp({len(exact1)} exact,{len(near1)} near) 5bkt=-{max5*100:.2f}pp({len(exact5)} exact,{len(near5)} near)"
    )

json.dump(out, open("lab_rows_v2.json", "w"), indent=1)
