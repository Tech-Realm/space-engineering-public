# Roll up a multi-level bill of materials into total quantities and cost per top-level assembly

## Goal

Roll up a multi-level bill of materials into total quantities and cost per top-level assembly.

## Steps

1. Export the BOM as parent/child/qty and current part costs.
2. Run bom.py for the top assembly and build quantity.
3. Add labour and overhead separately.

## Edge cases

- Any part listed as a parent is treated as an assembly (its own cost is ignored); buy-and-modify parts need their own leaf row.
- Scrap/yield allowances multiply quantities.

## Don'ts

- Don't ignore cycles; the script stops on them.

## Routes (free first)

1. `python-stdlib`: `code/bom.py` (no install).
