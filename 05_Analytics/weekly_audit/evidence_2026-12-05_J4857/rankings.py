import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[3]
sc = json.load(open(ROOT / "05_Analytics/owb/studio_ctr.json"))
snap = json.load(open(ROOT / "05_Analytics/owb/snapshots/2026-12-05.json"))
vids_snap = snap["videos"] if isinstance(snap["videos"], dict) else {v["id"]: v for v in snap["videos"]}
ana28 = snap["analytics"]["last28"]
ana7 = snap["analytics"]["last7"]

QUARANTINED_RETENTION_IDS = {"ffYKoNVPoqg", "iyvWYFP_ETA"}

longs = []
shorts = []
for vid, s in sc["videos"].items():
    m = vids_snap.get(vid, {})
    a28 = ana28.get(vid, {})
    a7 = ana7.get(vid, {})
    rec = {
        "id": vid,
        "format": m.get("format", "?"),
        "publishedAt": m.get("publishedAt", ""),
        "title": m.get("title", ""),
        "studio_views": s.get("views"),
        "studio_impressions": s.get("impressions"),
        "studio_ctr_pct": s.get("impressionsCtr"),
        "studio_stayed_pct": s.get("stayedToWatch"),
        "studio_avg_view_pct": s.get("avgViewPct"),
        "studio_avg_view_s": s.get("avgViewSeconds"),
        "yta_last28_views": a28.get("views", 0),
        "yta_last7_views": a7.get("views", 0),
    }
    if rec["format"] == "long":
        longs.append(rec)
    elif rec["format"] == "short":
        shorts.append(rec)

longs_ctr_elig = [r for r in longs if (r["studio_impressions"] or 0) >= 100 and r["studio_ctr_pct"] is not None]
longs_ctr_sorted = sorted(longs_ctr_elig, key=lambda x: (-x["studio_ctr_pct"], -(x["studio_impressions"] or 0)))

longs_recent_small = sorted(
    [r for r in longs if r["publishedAt"] >= "2026-11-01" and (r["studio_impressions"] or 0) < 100],
    key=lambda x: x["publishedAt"],
)

longs_ret_elig30 = sorted(
    [r for r in longs if (r["studio_views"] or 0) >= 30 and r["studio_avg_view_pct"] is not None],
    key=lambda x: -x["studio_avg_view_pct"],
)

# Mature 28d Shorts: published 2026-11-05..2026-12-03T07:07:40Z, >=100 Studio views
shorts_28d_mat = [
    r for r in shorts
    if "2026-11-05T00:00:00Z" <= r["publishedAt"] <= "2026-12-03T07:07:40Z"
    and (r["studio_views"] or 0) >= 100
]
shorts_28d_clean_ret = [r for r in shorts_28d_mat if r["id"] not in QUARANTINED_RETENTION_IDS]
shorts_apv_sorted = sorted(shorts_28d_clean_ret, key=lambda x: -(x["studio_avg_view_pct"] or 0))
shorts_stayed_sorted = sorted(shorts_28d_clean_ret, key=lambda x: -(x["studio_stayed_pct"] or 0))

out = {
    "studio_read_at": sc.get("readAt"),
    "snapshot_date": snap.get("date"),
    "yta_impressions_ctr_availability": "Unavailable via YouTube Analytics API v2 (API does not expose video impressions or impressionsCtr); Studio lifetime read studio_ctr.json (2026-12-05T07:07:40.464Z) is the sole CTR source.",
    "longs_ctr": {
        "eligibility": "Lifetime Studio >=100 impressions (n=7 of 21 longs; single lifetime Studio read 2026-12-05T07:07:40Z, no dated impression delta computed; 5 of 6 longs published since 1 Nov have only 22-64 impressions and are excluded as too small).",
        "count": len(longs_ctr_sorted),
        "top3": longs_ctr_sorted[:3],
        "bottom3": list(reversed(longs_ctr_sorted[-3:])),
        "all_eligible": longs_ctr_sorted,
        "recent_below_100_imp": longs_recent_small,
    },
    "longs_retention": {
        "eligibility": "Lifetime Studio >=30 views (n=5; only 2 longs >=100 views: VBaYRPp85Sw 232 v / 24.0%, 55AEQwvs36g 218 v / 15.2%; tiny recent samples 4-15 views excluded).",
        "count": len(longs_ret_elig30),
        "all_eligible": longs_ret_elig30,
    },
    "shorts_28d_mature": {
        "eligibility": "Public OWB Shorts published 2026-11-05..2026-12-03T07:07:40Z (>=48 h old at 5 Dec 07:07:40Z read) with >=100 Studio views (n=16 total; n=14 excluding 28 Nov watch-time/retention quarantined IDs ffYKoNVPoqg and iyvWYFP_ETA).",
        "quarantined_excluded_from_retention": sorted(QUARANTINED_RETENTION_IDS),
        "count_clean": len(shorts_28d_clean_ret),
        "top3_avg_view_pct": shorts_apv_sorted[:3],
        "bottom3_avg_view_pct": list(reversed(shorts_apv_sorted[-3:])),
        "top3_stayed_to_watch": shorts_stayed_sorted[:3],
        "bottom3_stayed_to_watch": list(reversed(shorts_stayed_sorted[-3:])),
    },
}
json.dump(out, open("rankings_2026-12-05.json", "w"), indent=1)
print("rankings_2026-12-05.json written OK:", out["longs_ctr"]["count"], "longs CTR,", out["longs_retention"]["count"], "longs ret,", out["shorts_28d_mature"]["count_clean"], "clean 28d Shorts")
