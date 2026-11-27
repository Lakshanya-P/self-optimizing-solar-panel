# power.py: FUNCTION GoToSleep

import time
import alarm


def go_to_sleep(minutes):
    """Deep-sleep, then the board restarts and runs code.py again.
    Note: while plugged into USB, CircuitPython only fakes deep sleep."""
    print("Sleeping for", minutes, "minutes")
    wake = alarm.time.TimeAlarm(monotonic_time=time.monotonic() + minutes * 60)
    alarm.exit_and_deep_sleep_until_alarms(wake)
