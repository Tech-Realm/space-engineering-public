#!/usr/bin/env python3
"""usage: bom.py bom.csv costs.csv TOP [--units 1]"""
import argparse, csv, collections
ap = argparse.ArgumentParser(); ap.add_argument("bom"); ap.add_argument("costs"); ap.add_argument("top"); ap.add_argument("--units", type=float, default=1); a = ap.parse_args()
kids = collections.defaultdict(list)
for r in csv.DictReader(open(a.bom)): kids[r["parent"]].append((r["child"], float(r["qty"])))
cost = {r["part"]: float(r["unit_cost"]) for r in csv.DictReader(open(a.costs))}
need = collections.Counter()
def explode(p, q, path=()):
    if p in path: raise SystemExit("cycle at %s" % p)
    if not kids.get(p): need[p] += q; return
    for c, k in kids[p]: explode(c, q * k, path + (p,))
explode(a.top, a.units)
for p, q in sorted(need.items()): print("%-10s qty %g cost %.2f" % (p, q, q * cost[p]))
print("total %.2f" % sum(q * cost[p] for p, q in need.items()))
