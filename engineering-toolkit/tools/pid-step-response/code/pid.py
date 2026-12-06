#!/usr/bin/env python3
"""usage: pid.py --kp 2 --ki 1 --kd 0 [--K 1 --tau 2 --t 20 --dt 0.01]"""
import argparse
ap = argparse.ArgumentParser()
for k, v in (("kp", 1), ("ki", 0), ("kd", 0), ("K", 1), ("tau", 2), ("t", 20), ("dt", 0.01)): ap.add_argument("--" + k, type=float, default=v)
a = ap.parse_args(); y = integ = 0.0; prev = 1.0; peak = 0.0; settle = 0.0; n = int(a.t / a.dt)
for i in range(n):
    e = 1.0 - y; integ += e * a.dt; der = (e - prev) / a.dt; prev = e
    u = a.kp * e + a.ki * integ + a.kd * der
    y += a.dt * (a.K * u - y) / a.tau; peak = max(peak, y)
    if abs(1 - y) > 0.02: settle = (i + 1) * a.dt
print("final %.3f sse %.3f overshoot %.1f%% settling %.2f s" % (y, 1 - y, max(0, peak - 1) * 100, settle))
