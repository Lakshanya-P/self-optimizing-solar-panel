# Tests

`test_logic.py` checks the tracker's logic on a regular PC, no board needed.
It covers the sun math, roof-pitch aiming, backtracking, servo limits, the
cloudy-day hysteresis, and saving state across sleep.

From the repo folder, run:

    python -m unittest discover tests
