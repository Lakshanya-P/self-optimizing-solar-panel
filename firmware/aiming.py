# aiming.py — FUNCTIONS AimAtSun, Backtrack, KeepInLimits
# An "angle" here is a (pan, tilt) tuple in servo degrees.


def flat_angle():
    """Return the parked/flat position from config."""
    # TODO
    raise NotImplementedError


def aim_at_sun(sun_height, sun_direction):
    """
    Pseudocode:
        Compare how far east/west the sun is to how high it is
        Adjust for the roof pitch
        SET Angle TO the tilt that faces the sun most directly
        RETURN Angle
    """
    # TODO
    raise NotImplementedError


def backtrack(angle, sun_height):
    """Tilt back at low sun so the panel doesn't shade its neighbors."""
    # TODO: write pseudocode for this first, then code it
    raise NotImplementedError


def keep_in_limits(angle):
    """Clamp pan and tilt to the servo limits in config."""
    # TODO
    raise NotImplementedError
