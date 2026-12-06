# Simulate a PID controller on a first-order process and report overshoot, settling time and steady-state error

## Goal

Simulate a PID controller on a first-order process and report overshoot, settling time and steady-state error.

## Steps

1. Identify the process gain K and time constant tau from a step test.
2. Simulate candidate gains with pid.py.
3. Apply the best gains on the real system with output limits and a manual-override ready.

## Edge cases

- Dead time is not modelled; add a delay for real thermal/flow processes.
- Integral windup when the actuator saturates.

## Don'ts

- Don't tune live on equipment that can hurt someone.

## Routes (free first)

1. `python-stdlib`: `code/pid.py` (no install).
