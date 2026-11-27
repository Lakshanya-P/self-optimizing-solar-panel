# code.py: CircuitPython runs this file every time the board wakes.
# FUNCTION Main from docs/pseudocode.md.

import config
from state import load_state, save_state
from timekeeping import check_time
from sun import find_sun
from sensing import is_too_cloudy
from aiming import aim_at_sun, backtrack, keep_in_limits, flat_angle
from motion import move_panel
from power import go_to_sleep


def main():
    state = load_state()
    sleep_minutes = config.SLEEP_MINUTES

    if not check_time(state):
        print("Clock not set, parking flat")
        target = flat_angle()
    else:
        sun_height, sun_direction = find_sun()
        print("Sun height {:.1f}, direction {:.1f}".format(sun_height, sun_direction))

        if sun_height <= 0:
            target = flat_angle()
            sleep_minutes = config.NIGHT_SLEEP_MINUTES
        elif is_too_cloudy(state):
            target = flat_angle()
        else:
            aim = aim_at_sun(sun_height, sun_direction)
            if aim is None:              # sun is behind the roof
                target = flat_angle()
            else:
                target = keep_in_limits(backtrack(aim))

    move_panel(target, state)
    save_state(state)
    go_to_sleep(sleep_minutes)


try:
    main()
except Exception as e:
    # Never stay awake after an error; that would drain the battery
    print("Error:", e)
    go_to_sleep(config.SLEEP_MINUTES)
