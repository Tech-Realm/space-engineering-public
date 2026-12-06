#!/usr/bin/env python3
"""usage: beam.py --span 4 --udl 5 --E 200e9 --I 8.0e-6 --S 1.0e-4   (SI: m, kN/m or kN, Pa, m^4, m^3)  [--point 10]"""
import argparse
ap = argparse.ArgumentParser(); ap.add_argument("--span", type=float, required=True); ap.add_argument("--udl", type=float, default=0)
ap.add_argument("--point", type=float, default=0); ap.add_argument("--E", type=float, required=True); ap.add_argument("--I", type=float, required=True)
ap.add_argument("--S", type=float, required=True); ap.add_argument("--limit", type=float, default=360); a = ap.parse_args()
L, w, P = a.span, a.udl * 1e3, a.point * 1e3
M = w * L ** 2 / 8 + P * L / 4; d = 5 * w * L ** 4 / (384 * a.E * a.I) + P * L ** 3 / (48 * a.E * a.I)
print("M_max %.2f kNm stress %.1f MPa deflection %.2f mm allowable %.2f mm %s" % (M / 1e3, M / a.S / 1e6, d * 1e3, L / a.limit * 1e3, "OK" if d <= L / a.limit else "FAILS"))
print("NOTE: Educational/estimating aid only; designs that carry loads or mains power need a licensed engineer's sign-off.")
