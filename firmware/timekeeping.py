# timekeeping.py: FUNCTION CheckTime
# The DS3231 RTC keeps time through sleep and power loss. WiFi (NTP)
# corrects it once a day, or right away if the RTC lost power.
# All times are UTC, which is what the sun math expects.

import os
import time
import board
import rtc
import config


def _time_is_valid():
    return time.localtime().tm_year >= 2025


def _rtc_chip():
    if config.TIME_SOURCE not in ("rtc", "both"):
        return None
    try:
        import adafruit_ds3231
        return adafruit_ds3231.DS3231(board.I2C())
    except Exception as e:
        print("RTC not found:", e)
        return None


def _internet_time():
    """Return the current UTC time from an NTP server, or None."""
    import wifi
    try:
        import socketpool
        import adafruit_ntp
        wifi.radio.enabled = True
        wifi.radio.connect(
            os.getenv("CIRCUITPY_WIFI_SSID"),
            os.getenv("CIRCUITPY_WIFI_PASSWORD"),
            timeout=config.WIFI_TIMEOUT_S,
        )
        pool = socketpool.SocketPool(wifi.radio)
        return adafruit_ntp.NTP(pool, tz_offset=0).datetime
    except Exception as e:
        print("WiFi time sync failed:", e)
        return None
    finally:
        wifi.radio.enabled = False   # WiFi is the biggest power draw


def check_time(state):
    """Make sure the board's clock is right. Returns True if the time can be trusted."""
    board_clock = rtc.RTC()
    chip = _rtc_chip()

    # 1. Copy the RTC's time onto the board's clock
    if chip is not None and not chip.lost_power:
        board_clock.datetime = chip.datetime

    # 2. Decide whether to sync over WiFi
    if config.TIME_SOURCE in ("wifi", "both"):
        overdue = time.time() - state["last_sync"] > config.TIME_SYNC_HOURS * 3600
        rtc_lost = chip is not None and chip.lost_power
        if overdue or rtc_lost or not _time_is_valid():
            now = _internet_time()
            if now is not None:
                board_clock.datetime = now
                if chip is not None:
                    chip.datetime = now   # also clears lost_power
                state["last_sync"] = time.time()
                print("Clock synced over WiFi")
            elif _time_is_valid():
                # No WiFi: keep using the RTC and try again in an hour
                state["last_sync"] = time.time() - (config.TIME_SYNC_HOURS - 1) * 3600

    return _time_is_valid()
