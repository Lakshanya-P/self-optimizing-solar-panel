# timekeeping.py — FUNCTION CheckTime


def check_time(state):
    """
    Pseudocode:
        IF clock is not set OR it has been 6 hours since last sync THEN
            Connect to WiFi
            Get the exact time from an internet time server
            Set the board's clock
            Turn WiFi off
        END IF

    If config.TIME_SOURCE == "rtc", read the DS3231 instead and skip WiFi.
    """
    # TODO
    raise NotImplementedError
