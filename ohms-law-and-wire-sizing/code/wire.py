#!/usr/bin/env python3
"""usage: wire.py --watts 120 --volts 12 --length 5 [--maxdrop 3]"""
import argparse
ap = argparse.ArgumentParser(); ap.add_argument("--watts", type=float, required=True); ap.add_argument("--volts", type=float, required=True)
ap.add_argument("--length", type=float, required=True); ap.add_argument("--maxdrop", type=float, default=3); a = ap.parse_args()
I = a.watts / a.volts; rho = 1.68e-8
print("current %.2f A" % I)
for mm2 in (0.75, 1, 1.5, 2.5, 4, 6, 10, 16, 25):
    R = rho * 2 * a.length / (mm2 * 1e-6); drop = I * R / a.volts * 100
    print("  %5.2f mm2 drop %.2f%%" % (mm2, drop))
    if drop <= a.maxdrop:
        print("choose %g mm2 (also check the ampacity table for %.1f A)" % (mm2, I)); break
else:
    print("no size under %.1f%%: raise voltage or shorten the run" % a.maxdrop)
