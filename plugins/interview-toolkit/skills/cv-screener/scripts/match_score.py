#!/usr/bin/env python3
"""Compute a weighted CV-to-JD match % with KO override.

Usage: python3 match_score.py input.json   (or pipe JSON on stdin)
See references/scoring-algorithm.md for the input format.
"""
import json
import sys


def band(pct):
    if pct >= 75:
        return "Shortlist"
    if pct >= 60:
        return "Consider"
    return "Reject"


def main():
    raw = open(sys.argv[1]).read() if len(sys.argv) > 1 else sys.stdin.read()
    data = json.loads(raw)
    candidates = data if isinstance(data, list) else [data]
    results = []
    for c in candidates:
        crit = c["criteria"]
        weighted = [x for x in crit if x.get("type") != "KO"]
        total_w = sum(float(x["weight"]) for x in weighted)
        if abs(total_w - 100) > 0.5:
            print(f"[warn] {c.get('candidate')}: weights sum to {total_w}, normalising to 100", file=sys.stderr)
        pct = 0.0
        for x in weighted:
            s = float(x["score"])
            if not 0 <= s <= 4:
                raise ValueError(f"score out of range for {x['name']}: {s}")
            pct += s / 4 * float(x["weight"]) * (100 / total_w)
        pct = round(pct)
        kos = [x for x in crit if x.get("type") == "KO"]
        failed = [x["name"] for x in kos if str(x.get("status", "")).lower() == "not met"]
        unclear = [x["name"] for x in kos if str(x.get("status", "")).lower() == "unclear"]
        b = "Reject (KO)" if failed else band(pct)
        results.append({"candidate": c.get("candidate", "Candidate"), "match_pct": pct, "band": b,
                        "ko_failed": failed, "ko_unclear": unclear})
    results.sort(key=lambda r: (r["band"].startswith("Reject (KO)"), -r["match_pct"]))
    print(json.dumps(results, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
