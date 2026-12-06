# Compute current, power and copper-wire voltage drop for a DC run and pick the smallest wire under a drop limit

## Goal

Compute current, power and copper-wire voltage drop for a DC run and pick the smallest wire under a drop limit.

## Steps

1. Total the load in watts.
2. Run wire.py with the one-way run length.
3. Pick the larger of the drop-based size and the ampacity-table size; fuse at the source.

## Edge cases

- AC mains circuits follow local wiring codes; this is for low-voltage DC.
- High ambient temperature lowers ampacity.

## Don'ts

- Don't work on mains wiring without a licensed electrician.

## Routes (free first)

1. `python-stdlib`: `code/wire.py` (no install).
