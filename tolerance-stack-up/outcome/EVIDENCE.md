# Evidence: tolerance-stack-up

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check tolerance-stack-up`.

## Checks

```yaml
checks:
  - name: stack-fixture
    run: "python3 code/stack.py outcome/fixtures/s.csv --min 0.1 --max 1.0"
    expect_regex: "worst_case gap 0\\.050\\.\\.0\\.950 FAIL\\nrss gap 0\\.231\\.\\.0\\.769 PASS"
```

## Version 1.0.0: 10 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:17:19 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.07 |
| 2026-12-04T00:17:19 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T00:17:19 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.05 |
| 2026-12-04T10:11:58 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T17:57:21 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.39 |
| 2026-12-04T17:57:21 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.14 |
| 2026-12-04T17:57:21 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.11 |
| 2026-12-04T18:09:03 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.17 |
| 2026-12-04T18:09:03 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.15 |
| 2026-12-04T18:09:04 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.32 |

## Inputs (fixtures)

- `outcome/fixtures/s.csv`

