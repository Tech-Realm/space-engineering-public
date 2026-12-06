#!/usr/bin/env python3
"""usage: units.py VALUE FROM TO   e.g. units.py 100 psi kPa ; units.py 25 C F"""
import sys
U = {"m": ("L", 1), "mm": ("L", 1e-3), "cm": ("L", 1e-2), "km": ("L", 1e3), "in": ("L", 0.0254), "ft": ("L", 0.3048), "mi": ("L", 1609.344),
     "kg": ("M", 1), "g": ("M", 1e-3), "lb": ("M", 0.45359237), "N": ("F", 1), "kN": ("F", 1e3), "lbf": ("F", 4.4482216152605),
     "Pa": ("P", 1), "kPa": ("P", 1e3), "MPa": ("P", 1e6), "bar": ("P", 1e5), "psi": ("P", 6894.757293168),
     "W": ("W", 1), "kW": ("W", 1e3), "hp": ("W", 745.69987158227), "J": ("E", 1), "kWh": ("E", 3.6e6), "BTU": ("E", 1055.05585262)}
T = {"C": (1, 0), "F": (5 / 9, -32 * 5 / 9), "K": (1, -273.15)}
v, a, b = float(sys.argv[1]), sys.argv[2], sys.argv[3]
if a in T:
    c = v * T[a][0] + T[a][1]; out = (c - T[b][1]) / T[b][0]
else:
    if U[a][0] != U[b][0]: sys.exit("incompatible units %s -> %s" % (a, b))
    out = v * U[a][1] / U[b][1]
print("%g %s = %.6g %s" % (v, a, out, b))
