# engineering-toolkit

**Saves:** Looking for and vetting 6 separate small packs: one install, one set of checks.
**Insight:** Each tool is small on its own; together, with fixtures and checks, they cover the routine engineering jobs an agent otherwise rewrites each time.

This pack merges 6 earlier single-purpose packs. Nothing was rewritten: each tool keeps its own folder, spec, code, fixture and check.

## Goal

Pick the tool for the job, read its own spec, run it from its folder.

## Tools

| Tool | What it does | Spec |
|---|---|---|
| `beam-deflection` | check a simply supported beam: max bending moment, stress and deflection against span/360 | `tools/beam-deflection/spec/SPEC.md` |
| `bill-of-materials-costing` | roll up a multi-level bill of materials into total quantities and cost per top-level assembly | `tools/bill-of-materials-costing/spec/SPEC.md` |
| `ohms-law-and-wire-sizing` | compute current, power and copper-wire voltage drop for a DC run and pick the smallest wire under a drop limit | `tools/ohms-law-and-wire-sizing/spec/SPEC.md` |
| `pid-step-response` | simulate a PID controller on a first-order process and report overshoot, settling time and steady-state error | `tools/pid-step-response/spec/SPEC.md` |
| `tolerance-stack-up` | analyse a linear tolerance stack with worst-case and RSS methods and check it against a gap requirement | `tools/tolerance-stack-up/spec/SPEC.md` |
| `unit-converter` | convert engineering quantities between SI and imperial units (length, mass, force, pressure, power, energy, temperature) | `tools/unit-converter/spec/SPEC.md` |

## Routes (free first)

1. `local` (free): `cd tools/<tool>` and run the command in that tool's spec.

## Steps

1. Find the tool in the table.
2. `cd tools/<tool>` and follow `spec/SPEC.md` there (commands are written relative to that folder).
3. `lp pack check` on this pack runs every tool's check.

## Edge cases

- Each tool states its own limits in its spec.
- The old pack ids are archived, not deleted: `archive-2026-12/<tool>` holds the original pack.

## Don'ts

- Don't treat a tool's output as professional advice (legal, medical, engineering sign-off); they are calculators and checkers.

## Evidence

Every tool's original check runs unchanged from its folder; see `outcome/checks.yaml`.
