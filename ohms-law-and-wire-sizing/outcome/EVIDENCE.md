# Evidence: ohms-law-and-wire-sizing

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check ohms-law-and-wire-sizing`.

## Checks

```yaml
checks:
  - name: wire-12v
    run: "python3 code/wire.py --watts 120 --volts 12 --length 5"
    expect_regex: "current 10\\.00 A[\\s\\S]*4\\.00 mm2 drop 3\\.50%\\n[\\s\\S]*choose 6 mm2"
```

## Version 1.0.0: 10 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:17:18 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.05 |
| 2026-12-04T00:17:18 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.05 |
| 2026-12-04T00:17:18 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.05 |
| 2026-12-04T10:11:56 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.2 |
| 2026-12-04T17:57:19 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.14 |
| 2026-12-04T17:57:20 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.17 |
| 2026-12-04T17:57:20 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.21 |
| 2026-12-04T18:09:03 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.11 |
| 2026-12-04T18:09:03 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.09 |
| 2026-12-04T18:09:03 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.12 |

