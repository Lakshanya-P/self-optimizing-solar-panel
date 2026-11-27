# code.py — CircuitPython runs this file every time the board wakes.
# Mirrors FUNCTION Main from docs/pseudocode.md.

import config
from state import load_state, save_state
from timekeeping import check_time
from sun import find_sun
from sensing import is_too_cloudy
from aiming import aim_at_sun, backtrack, keep_in_limits, flat_angle
from motion import move_panel
from power import go_to_sleep


def main():
    state = load_state()  # last panel angle, tracking on/off

    check_time(state)

    sun_height, sun_direction = find_sun()

    if sun_height < 0:
        target = flat_angle()
    elif is_too_cloudy(state):
        target = flat_angle()
    else:
        target = aim_at_sun(sun_height, sun_direction)
        target = backtrack(target, sun_height)
        target = keep_in_limits(target)

    move_panel(target, state)
    save_state(state)
    go_to_sleep(config.SLEEP_MINUTES)


main()
