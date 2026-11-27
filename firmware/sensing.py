# sensing.py — FUNCTION IsTooCloudy (reads the INA219)


def read_panel_power():
    """Average config.LIGHT_SAMPLES INA219 power readings, in watts."""
    # TODO
    raise NotImplementedError


def is_too_cloudy(state):
    """
    Pseudocode:
        Read the light sensor 5 times and average the readings
        IF Tracking is ON AND light is below StopLevel THEN
            SET Tracking TO OFF
        ELSE IF Tracking is OFF AND light is above StartLevel THEN
            SET Tracking TO ON
        END IF
        RETURN (Tracking is OFF)
    """
    # TODO
    raise NotImplementedError
