# motion.py: FUNCTION MovePanel
# Servos only get power (through the TPS22917 load switch) while moving.

import time
import board
import digitalio
import pwmio
from adafruit_motor import servo
import config


def _make_servo(pin_name, start_angle):
    pwm = pwmio.PWMOut(getattr(board, pin_name), duty_cycle=0, frequency=50)
    s = servo.Servo(pwm, actuation_range=180,
                    min_pulse=config.SERVO_MIN_PULSE,
                    max_pulse=config.SERVO_MAX_PULSE)
    s.angle = start_angle
    return pwm, s


def move_panel(angle, state):
    """Move to (pan, tilt), then cut servo power and save the new position."""
    pan, tilt = angle
    old_pan, old_tilt = state["pan"], state["tilt"]

    if (abs(pan - old_pan) < config.MOVE_DEADBAND_DEG
            and abs(tilt - old_tilt) < config.MOVE_DEADBAND_DEG):
        print("Already aimed, skipping move")
        return

    # Send the last known position first so the servos don't jump at power-on
    pan_pwm, pan_servo = _make_servo(config.PAN_SERVO_PIN, old_pan)
    tilt_pwm, tilt_servo = _make_servo(config.TILT_SERVO_PIN, old_tilt)
    power = digitalio.DigitalInOut(getattr(board, config.SERVO_POWER_PIN))
    power.switch_to_output(value=True)

    try:
        time.sleep(0.2)
        # Move in small steps to avoid big current spikes
        distance = max(abs(pan - old_pan), abs(tilt - old_tilt))
        steps = max(1, int(distance / config.STEP_DEG))
        for i in range(1, steps + 1):
            pan_servo.angle = old_pan + (pan - old_pan) * i / steps
            tilt_servo.angle = old_tilt + (tilt - old_tilt) * i / steps
            time.sleep(config.STEP_DELAY_S)
        time.sleep(0.5)   # let the servos settle
    finally:
        power.value = False
        power.deinit()
        pan_pwm.deinit()
        tilt_pwm.deinit()

    state["pan"], state["tilt"] = pan, tilt
    print("Moved to pan {}, tilt {}".format(pan, tilt))
