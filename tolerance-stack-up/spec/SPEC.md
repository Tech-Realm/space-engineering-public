# Analyse a linear tolerance stack with worst-case and RSS methods and check it against a gap requirement

## Goal

Analyse a linear tolerance stack with worst-case and RSS methods and check it against a gap requirement.

## Steps

1. Draw the loop: each dimension with direction (+ adds to the gap, - reduces).
2. Run stack.py.
3. If worst case fails but RSS passes, decide based on volume and process capability.

## Edge cases

- RSS assumes independent, centred, normal distributions.
- Geometric tolerances (flatness, position) need converting to linear contributions.

## Don'ts

- Don't use RSS for safety-critical fits.

## Routes (free first)

1. `python-stdlib`: `code/stack.py` (no install).
