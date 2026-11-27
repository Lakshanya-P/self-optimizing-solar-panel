# config.py — every setting you might change lives here.
# TODO: fill in real values and delete the TODO comments as you decide them.

# ---------- Location ----------
LATITUDE = 0.0       # TODO: degrees, north is positive
LONGITUDE = 0.0      # TODO: degrees, east is positive (US is negative)
UTC_OFFSET = -6      # hours from UTC (Central Standard Time = -6)

# ---------- Roof ----------
ROOF_PITCH_DEG = 0.0    # TODO: roof slope in degrees
ROOF_FACING_DEG = 180.0 # TODO: compass direction the roof faces (180 = south)

# ---------- Timing ----------
NIGHT_SLEEP_MINUTES = 60
WIFI_TIMEOUT_S = 10

# ---------- Tracking ----------
TRACKING_MODE = "dual"  # TODO: "single" (east-west tilt only) or "dual" (pan + tilt)
SLEEP_MINUTES = 15      # how long to deep-sleep between moves
PAN_CENTER = 90
PAN_DIRECTION = 1
TILT_FLAT = 75
TILT_DIRECTION = 1

# ---------- Time source ----------
TIME_SOURCE = "both"    # RTC keeps time, Wifi corrects when available
TIME_SYNC_HOURS = 24     

# ---------- Cloud lockout (INA219 panel power, in watts) ----------
STOP_LEVEL_W = 0.0      # TODO: stop tracking below this
START_LEVEL_W = 0.0     # TODO: resume above this (must be higher than STOP_LEVEL_W)
LIGHT_SAMPLES = 5       # readings to average

# ---------- Backtracking ----------
BACKTRACK_BELOW_DEG = 0.0  # TODO: sun height where backtracking starts
PANEL_WIDTH_M = 0.0        # TODO: for shading math
ROW_SPACING_M = 0.0        # TODO: distance to neighboring panel

# ---------- Servo limits (degrees) ----------
PAN_MIN, PAN_MAX = 0, 180
TILT_MIN, TILT_MAX = 0, 150
FLAT_PAN, FLAT_TILT = 90, 0  # TODO: confirm what "flat" means on your mount

# ---------- Pins ----------
# TODO: match these to your final schematic
PAN_SERVO_PIN = "D5"
TILT_SERVO_PIN = "D6"
SERVO_POWER_PIN = "D9"  # TPS22917 enable

# ---------- Servos ----------
SERVO_MIN_PULSE = 500
SERVO_MAX_PULSE = 2400

MOVE_DEADBAND_DEG = 2
STEP_DEG = 2
STEP_DELAY_S = 0.02

# ---------- Secrets ----------
# WiFi name/password go in settings.toml on the board, NOT in this file.
