#!/usr/bin/env python3
"""usage: stack.py stack.csv --min 0.1 --max 1.0"""
import argparse, csv, math
ap = argparse.ArgumentParser(); ap.add_argument("csv"); ap.add_argument("--min", type=float, required=True); ap.add_argument("--max", type=float, required=True); a = ap.parse_args()
rows = list(csv.DictReader(open(a.csv)))
nom = sum(float(r["nominal"]) * int(r["dir"]) for r in rows); wc = sum(float(r["tol"]) for r in rows); rss = math.sqrt(sum(float(r["tol"]) ** 2 for r in rows))
for name, t in (("worst_case", wc), ("rss", rss)):
    lo, hi = nom - t, nom + t
    print("%s gap %.3f..%.3f %s" % (name, lo, hi, "PASS" if lo >= a.min and hi <= a.max else "FAIL"))
