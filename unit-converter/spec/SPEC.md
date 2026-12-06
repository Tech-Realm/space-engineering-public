# Convert engineering quantities between SI and imperial units (length, mass, force, pressure, power, energy, temperature)

## Goal

Convert engineering quantities between SI and imperial units (length, mass, force, pressure, power, energy, temperature).

## Steps

1. Run `units.py VALUE FROM TO`.
2. Keep units on every number in calculations and drawings.

## Edge cases

- Gauge vs absolute pressure (psig/psia) is not a unit conversion.
- Temperature differences convert without the offset.

## Don'ts

- Don't round intermediate values.

## Routes (free first)

1. `python-stdlib`: `code/units.py` (no install).
