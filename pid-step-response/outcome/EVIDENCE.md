# Evidence: pid-step-response

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check pid-step-response`.

## Checks

```yaml
checks:
  - name: p-only
    run: "python3 code/pid.py --kp 2"
    expect_regex: "final 0\\.667 sse 0\\.333"
  - name: pi
    run: "python3 code/pid.py --kp 2 --ki 1"
    expect_regex: "final 1\\.0\\d\\d sse -?0\\.0\\d\\d"
```

## Version 1.0.0: 10 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:17:19 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T00:17:19 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.2 |
| 2026-12-04T00:17:19 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T10:11:57 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.18 |
| 2026-12-04T17:57:20 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.45 |
| 2026-12-04T17:57:20 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.36 |
| 2026-12-04T17:57:21 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.49 |
| 2026-12-04T18:09:03 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.24 |
| 2026-12-04T18:09:03 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.24 |
| 2026-12-04T18:09:03 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.3 |

