#!/usr/bin/env python3
"""Plan weekly (J4776) and 7/2/0-day lane research; --run executes the plan.

Uses topic_wave's shared quota ledger. Due lane checks precede weekly research.
Never changes a schedule, claims another job, or writes operational scores.
Each row needs reviewed `topicResearch`: {phrases: [...], pattern: ..., exclude: [...]}.
Saved results go to --out; review with topic_wave --rescore before --write.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import pathlib
import re

import topic_wave as tw


def day(value):
    try:
        return dt.date.fromisoformat(str(value)[:10])
    except ValueError:
        return None


def plan(doc, today, mode="weekly", max_pages=1):
    pending = []
    for row in doc["items"]:
        air = day(row.get("air"))
        if row.get("retro") or (air and air < today):
            continue
        days = (air - today).days if air else None
        checks = [day(c.get("at")) for c in row.get("laneChecks", [])]
        last = max((c for c in checks if c), default=None)
        # Catch missed milestones too: 7-day window, then 2-day window, then launch morning.
        window = 0 if days == 0 else 2 if days is not None and days <= 2 else 7
        start = air - dt.timedelta(days=window) if air else None
        due = days is not None and 0 <= days <= 7 and (last is None or last < start)
        wave_at = day((row.get("wave") or {}).get("at"))
        weekly = mode == "weekly" and (wave_at is None or (today - wave_at).days >= 7)
        if due or weekly:
            config = row.get("topicResearch") or {}
            try:
                config = tw.load_config(row)
                ready = True
            except (ValueError, re.error):
                ready = False
            wave = row.get("wave") or {}
            last_api = str(wave.get("at") or "") if wave.get("source") == "youtube-data-api" else ""
            pending.append({"topic": row["id"], "reason": "lane" if due else "weekly", "lastApiRead": last_api,
                            "air": air.isoformat() if air else "", "ready": bool(ready),
                            "config": config, "cost": tw.plan_cost(config["phrases"], ["medium", "long"], max_pages) if ready else None})
    # Due lanes first by air date; weekly work oldest API read first (never read = first) so later rows are not starved.
    return sorted(pending, key=lambda p: (0, p["air"] or "9999", p["topic"]) if p["reason"] == "lane"
                  else (1, p["lastApiRead"], p["air"] or "9999", p["topic"]))


def execute(tasks, client, ledger, out, now):
    outcomes = []
    for task in tasks:
        if not task["ready"]:
            outcomes.append({"topic": task["topic"], "status": "needs reviewed phrases/pattern"})
            continue
        config = task["config"]
        dest = out / (task["topic"].replace(":", "-") + ".json")
        if dest.exists() or dest.with_suffix(".md").exists():
            raise ValueError(f"refusing to overwrite saved evidence: {dest.name}; choose a new --out directory")
        config = tw.validate_config(config)
        try:
            result = tw.bind_evidence(tw.run(client, ledger, config["phrases"], config["pattern"],
                            config["gapPhrase"], set(config["exclude"]), now=now), task["topic"], config)
        except (RuntimeError, ValueError) as e:   # J6838: one topic's API error does not end the batch
            if isinstance(e, tw.QuotaExhausted):
                raise
            outcomes.append({"topic": task["topic"], "status": "api error", "error": str(e)})
            continue
        out.mkdir(parents=True, exist_ok=True)
        dest.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
        dest.with_suffix(".md").write_text(tw.markdown(result, task["topic"]))
        outcomes.append({"topic": task["topic"], "status": "review" if result.get("complete") else "quota deferred",
                         "coverageComplete": result.get("coverageComplete", False),
                         "coverage": {k: c["complete"] for k, c in tw.coverage_of(result).items()} if result.get("complete") else {}})
        if not result.get("complete"):
            # Preserve deadline ordering: do not spend on weekly work after a due lane was deferred.
            outcomes.extend({"topic": t["topic"], "status": "deferred behind quota stop"}
                            for t in tasks[tasks.index(task) + 1:])
            break
    return outcomes


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--mode", choices=("weekly", "due"), default="due")
    ap.add_argument("--scores", type=pathlib.Path, default=tw.SCORES_PATH)
    ap.add_argument("--out", type=pathlib.Path)
    ap.add_argument("--config", type=pathlib.Path, help="topic-id to reviewed topicResearch configuration; keeps scores unchanged")
    ap.add_argument("--pages", type=int, choices=range(1, 6), default=1)
    ap.add_argument("--run", action="store_true", help="otherwise list work without API requests")
    a = ap.parse_args()
    now = tw.market_track.utc_now()
    doc = json.loads(a.scores.read_text())
    if a.config:
        configs = json.loads(a.config.read_text())
        known = {row["id"] for row in doc["items"]}
        unknown = sorted(set(configs) - known)
        if unknown:   # J6838: refused before any API call
            ap.error(f"--config names unknown topic ids: {', '.join(unknown)}")
        doc = {**doc, "items": [{**row, "topicResearch": configs.get(row["id"], row.get("topicResearch", {}))}
                                for row in doc["items"]]}
    tasks = plan(doc, now.date(), a.mode, a.pages)
    if a.run:
        if not a.out:
            ap.error("--run requires a new --out directory")
        ledger = tw.QuotaLedger()
        client = tw.Client(ledger)
        client.max_search_pages = a.pages
        tasks = execute(tasks, client, ledger, a.out, now)
    print(json.dumps(tasks, indent=2))


if __name__ == "__main__":
    main()
