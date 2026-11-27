# aiming.py: FUNCTIONS AimAtSun, Backtrack, KeepInLimits
#
# AimAtSun and Backtrack work in the ROOF's frame of reference:
#   rel_az  = sun direction measured from straight down the roof (degrees)
#   zenith  = how far the panel tilts away from lying flat on the roof
# KeepInLimits converts that into the two servo angles and clamps them.

import math
import config


def flat_angle():
    """Servo angles that lay the panel flat on the roof."""
    return (config.PAN_CENTER, config.TILT_FLAT)


def aim_at_sun(sun_height, sun_direction):
    """Return (rel_az, zenith) that points the panel at the sun, adjusted
    for roof pitch. Returns None if the sun is behind the roof plane."""
    el = math.radians(sun_height)
    az = math.radians(sun_direction)
    facing = math.radians(config.ROOF_FACING_DEG)
    pitch = math.radians(config.ROOF_PITCH_DEG)

    # Sun direction as an (east, north, up) vector
    sun = (math.cos(el) * math.sin(az), math.cos(el) * math.cos(az), math.sin(el))

    # The roof's own axes, in the same (east, north, up) terms
    normal = (math.sin(pitch) * math.sin(facing),
              math.sin(pitch) * math.cos(facing),
              math.cos(pitch))
    down_roof = (math.cos(pitch) * math.sin(facing),
                 math.cos(pitch) * math.cos(facing),
                 -math.sin(pitch))
    across_roof = (math.cos(facing), -math.sin(facing), 0.0)

    def dot(a, b):
        return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]

    height_above_roof = math.degrees(math.asin(max(-1.0, min(1.0, dot(sun, normal)))))
    if height_above_roof <= 0:
        return None
    rel_az = math.degrees(math.atan2(dot(sun, across_roof), dot(sun, down_roof)))
    return (rel_az, 90 - height_above_roof)


def backtrack(aim):
    """At low sun, tilt back toward flat so this panel's shadow doesn't
    reach its neighbor (standard backtracking, like pvlib's single-axis model)."""
    rel_az, zenith = aim
    if config.PANEL_WIDTH_M <= 0 or config.ROW_SPACING_M <= 0:
        return aim
    coverage = config.PANEL_WIDTH_M / config.ROW_SPACING_M
    ratio = math.cos(math.radians(zenith)) / coverage
    if ratio >= 1:
        return aim          # no shading at this angle
    return (rel_az, zenith - math.degrees(math.acos(ratio)))


def keep_in_limits(aim):
    """Convert (rel_az, zenith) to (pan, tilt) servo angles within limits.
    The pan servo only covers 180 degrees, so for a sun behind the panel's
    pan range we turn the other way and tilt to the opposite side."""
    rel_az, zenith = aim
    if rel_az > 90:
        rel_az -= 180
        zenith = -zenith
    elif rel_az < -90:
        rel_az += 180
        zenith = -zenith

    pan = config.PAN_CENTER + config.PAN_DIRECTION * rel_az
    tilt = config.TILT_FLAT + config.TILT_DIRECTION * zenith
    pan = max(config.PAN_MIN, min(config.PAN_MAX, pan))
    tilt = max(config.TILT_MIN, min(config.TILT_MAX, tilt))
    return (round(pan), round(tilt))
