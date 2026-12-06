# Evidence: beam-deflection

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check beam-deflection`.

## Checks

```yaml
checks:
  - name: udl
    run: "python3 code/beam.py --span 4 --udl 5 --E 200e9 --I 8.0e-6 --S 1.0e-4"
    expect_regex: "M_max 10\\.00 kNm stress 100\\.0 MPa deflection 10\\.42 mm allowable 11\\.11 mm OK"
  - name: point-fails
    run: "python3 code/beam.py --span 4 --point 20 --E 200e9 --I 8.0e-6 --S 1.0e-4"
    expect_regex: "M_max 20\\.00 kNm[\\s\\S]*deflection 16\\.67 mm[\\s\\S]*FAILS"
```

## Version 1.0.0: 10 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:17:17 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T00:17:17 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.12 |
| 2026-12-04T00:17:17 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.11 |
| 2026-12-04T10:11:54 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.3 |
| 2026-12-04T17:57:18 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.25 |
| 2026-12-04T17:57:18 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.32 |
| 2026-12-04T17:57:18 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.26 |
| 2026-12-04T18:09:01 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.3 |
| 2026-12-04T18:09:02 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.58 |
| 2026-12-04T18:09:02 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.26 |

