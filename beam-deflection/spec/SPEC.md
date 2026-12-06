# Check a simply supported beam: max bending moment, stress and deflection against span/360

## Goal

Check a simply supported beam: max bending moment, stress and deflection against span/360.

## Steps

1. Get section properties (I, S) from the manufacturer's table.
2. Run beam.py with factored loads for strength and service loads for deflection.
3. Compare stress with the material's design strength; get a licensed engineer to sign off.

## Edge cases

- Cantilevers and continuous beams use different formulas.
- Lateral-torsional buckling is not checked here.

## Don'ts

- Don't use this for construction without professional review.

## Routes (free first)

1. `python-stdlib`: `code/beam.py` (no install).
