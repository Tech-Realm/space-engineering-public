# Evidence: unit-converter

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check unit-converter`.

## Checks

```yaml
checks:
  - name: psi-kpa
    run: "python3 code/units.py 100 psi kPa"
    expect_regex: "100 psi = 689\\.476 kPa"
  - name: c-f
    run: "python3 code/units.py 25 C F"
    expect_regex: "25 C = 77 F"
  - name: in-mm
    run: "python3 code/units.py 1 in mm"
    expect_regex: "1 in = 25\\.4 mm"
  - name: reject
    run: "python3 code/units.py 1 kg m; test $? -ne 0 && echo rejected"
    expect_regex: "rejected"
```

## Version 1.0.0: 10 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:17:20 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.15 |
| 2026-12-04T00:17:20 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.16 |
| 2026-12-04T00:17:20 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.19 |
| 2026-12-04T10:11:59 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.24 |
| 2026-12-04T17:57:21 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.34 |
| 2026-12-04T17:57:22 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.3 |
| 2026-12-04T17:57:22 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.33 |
| 2026-12-04T18:09:04 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.55 |
| 2026-12-04T18:09:04 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.36 |
| 2026-12-04T18:09:05 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.26 |

