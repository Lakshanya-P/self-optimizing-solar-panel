# sun.py: FUNCTION FindSun
# Low-precision solar position equations from the Astronomical Almanac
# (accurate to about 0.1 degree from 1950 to 2050, plenty for a tracker).
# The math is split so it stays accurate on the ESP32's 32-bit floats.
# Check results against NOAA's calculator: https://gml.noaa.gov/grad/solcalc/

import math
import time
import config


def sun_position(year, month, day, hour, minute, second, lat, lon):
    """Return (elevation, azimuth) in degrees for a UTC date and time.
    Elevation is degrees above the horizon. Azimuth is the compass
    direction, 0 = north, 90 = east, 180 = south, 270 = west."""
    # Days since the J2000 epoch, as whole days + a fraction
    y, m = year, month
    if m <= 2:
        y -= 1
        m += 12
    a = y // 100
    b = 2 - a + a // 4
    jd0 = (1461 * (y + 4716)) // 4 + (306001 * (m + 1)) // 10000 + day + b
    d0 = (jd0 - 1524 - 2451545) - 0.5          # days since J2000 at 0h UTC
    hours = hour + minute / 60 + second / 3600
    n = d0 + hours / 24

    # Sun's position along its path through the sky
    mean_lon = (280.460 + 0.9856474 * n) % 360
    anomaly = math.radians((357.528 + 0.9856003 * n) % 360)
    ecl_lon = math.radians(
        mean_lon + 1.915 * math.sin(anomaly) + 0.020 * math.sin(2 * anomaly)
    )
    tilt = math.radians(23.439 - 0.0000004 * n)   # Earth's axial tilt

    right_asc = math.degrees(
        math.atan2(math.cos(tilt) * math.sin(ecl_lon), math.cos(ecl_lon))
    )
    dec = math.asin(math.sin(tilt) * math.sin(ecl_lon))

    # Where that is in the local sky
    gmst = (6.697374558 + 0.06570982441908 * d0 + 1.00273790935 * hours) % 24
    hour_angle = math.radians((gmst * 15 + lon - right_asc) % 360)
    phi = math.radians(lat)

    sin_el = (math.sin(phi) * math.sin(dec)
              + math.cos(phi) * math.cos(dec) * math.cos(hour_angle))
    elevation = math.degrees(math.asin(max(-1.0, min(1.0, sin_el))))
    azimuth = math.degrees(math.atan2(
        -math.cos(dec) * math.sin(hour_angle),
        math.sin(dec) * math.cos(phi)
        - math.cos(dec) * math.sin(phi) * math.cos(hour_angle),
    )) % 360

    # Atmospheric refraction makes the sun look slightly higher near the horizon
    if elevation > -1:
        elevation += 1.02 / math.tan(
            math.radians(elevation + 10.3 / (elevation + 5.11))
        ) / 60

    return elevation, azimuth


def find_sun():
    """Return (SunHeight, SunDirection) right now, from the board's UTC clock."""
    t = time.localtime()
    return sun_position(
        t.tm_year, t.tm_mon, t.tm_mday, t.tm_hour, t.tm_min, t.tm_sec,
        config.LATITUDE, config.LONGITUDE,
    )
