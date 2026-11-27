# sensing.py: FUNCTION IsTooCloudy
# The INA219 measures how much power the panel is actually producing,
# which works as a light sensor for usable sunlight.

import time
import config


def read_panel_power():
    """Average config.LIGHT_SAMPLES INA219 power readings, in watts."""
    import board
    from adafruit_ina219 import INA219
    sensor = INA219(board.I2C())
    total = 0.0
    for _ in range(config.LIGHT_SAMPLES):
        total += sensor.power
        time.sleep(0.05)
    return total / config.LIGHT_SAMPLES


def update_tracking(light, tracking):
    """Hysteresis: two thresholds so the tracker doesn't flip on and off
    when the light hovers around one value."""
    if tracking and light < config.STOP_LEVEL_W:
        return False
    if not tracking and light > config.START_LEVEL_W:
        return True
    return tracking


def is_too_cloudy(state):
    """Return True if it's too dark to be worth moving."""
    light = read_panel_power()
    state["tracking"] = update_tracking(light, state["tracking"])
    print("Panel power: {:.3f} W, tracking: {}".format(light, state["tracking"]))
    return not state["tracking"]
