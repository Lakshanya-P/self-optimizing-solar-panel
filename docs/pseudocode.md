# Pseudocode

Each function maps to a file in `firmware/`.

| Function | File |
|---|---|
| Main | `code.py` |
| CheckTime | `timekeeping.py` |
| FindSun | `sun.py` |
| IsTooCloudy | `sensing.py` |
| AimAtSun, Backtrack, KeepInLimits | `aiming.py` |
| MovePanel | `motion.py` |
| GoToSleep | `power.py` |

```
FUNCTION Main
    Load SavedState  // last panel angle, tracking on/off
    CALL CheckTime
    SET SunHeight, SunDirection TO CALL FindSun
    IF SunHeight is below the horizon THEN
        SET TargetAngle TO Flat
    ELSE IF CALL IsTooCloudy is TRUE THEN
        SET TargetAngle TO Flat
    ELSE
        SET TargetAngle TO CALL AimAtSun(SunHeight, SunDirection)
        SET TargetAngle TO CALL Backtrack(TargetAngle)
        SET TargetAngle TO CALL KeepInLimits(TargetAngle)
    END IF
    CALL MovePanel(TargetAngle)
    Save SavedState
    CALL GoToSleep
END FUNCTION

FUNCTION CheckTime
    Read the time from the RTC
    IF RTC lost power OR 24 hours since last WiFi sync THEN
        TRY to connect to WiFi (give up after 10 seconds)
            Get the exact time from an internet time server
            Set the RTC to that time
            Save LastSync
        Turn WiFi off
    END IF
    Set the board's clock from the RTC
END FUNCTION

FUNCTION FindSun
    Get today's date and the current time
    Use the date, time, latitude, and longitude to calculate:
        SunHeight     (degrees above the horizon)
        SunDirection  (compass direction)
    RETURN SunHeight, SunDirection
END FUNCTION

FUNCTION IsTooCloudy
    Read the light sensor 5 times and average the readings
    IF Tracking is ON AND light is below StopLevel THEN
        SET Tracking TO OFF
    ELSE IF Tracking is OFF AND light is above StartLevel THEN
        SET Tracking TO ON
    END IF
    IF Tracking is OFF THEN
        RETURN TRUE
    ELSE
        RETURN FALSE
    END IF
END FUNCTION

FUNCTION AimAtSun(SunHeight, SunDirection)
    SET Pan TO SunDirection relative to the direction the roof faces
    SET Tilt TO SunHeight adjusted for the roof pitch
    RETURN (Pan, Tilt)
END FUNCTION

// TODO: Backtrack, KeepInLimits, MovePanel, GoToSleep
```
