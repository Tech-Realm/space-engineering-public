# Evidence: bill-of-materials-costing

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check bill-of-materials-costing`.

## Checks

```yaml
checks:
  - name: bom-fixture
    run: "python3 code/bom.py outcome/fixtures/bom.csv outcome/fixtures/costs.csv Table --units 2"
    expect_regex: "Bracket    qty 8 cost 12\\.00\\nLeg        qty 8 cost 48\\.00\\nScrew      qty 32 cost 3\\.20\\nTop        qty 2 cost 80\\.00\\ntotal 143\\.20"
```

## Version 1.0.0: 10 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:17:18 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T00:17:18 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T00:17:18 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.05 |
| 2026-12-04T10:11:54 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.22 |
| 2026-12-04T17:57:19 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.25 |
| 2026-12-04T17:57:19 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.13 |
| 2026-12-04T17:57:19 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.15 |
| 2026-12-04T18:09:02 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.19 |
| 2026-12-04T18:09:02 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.14 |
| 2026-12-04T18:09:02 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.09 |

## Inputs (fixtures)

- `outcome/fixtures/bom.csv`
- `outcome/fixtures/costs.csv`

