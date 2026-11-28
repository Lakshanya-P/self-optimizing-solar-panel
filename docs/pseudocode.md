# Pseudocode

Each function maps to a file in `firmware/`.

| Function | File |
|---|---|
| Main | `code.py` |
| Load / Save SavedState | `state.py` |
| CheckTime | `timekeeping.py` |
| FindSun | `sun.py` |
| IsTooCloudy | `sensing.py` |
| AimAtSun, Backtrack, KeepInLimits | `aiming.py` |
| MovePanel | `motion.py` |
| GoToSleep | `power.py` |

```
FUNCTION Main
    Load SavedState  // last panel angle, tracking on/off, last WiFi sync
    IF CALL CheckTime is FALSE THEN
        SET TargetAngle TO Flat
    ELSE
        SET SunHeight, SunDirection TO CALL FindSun
        IF SunHeight is below the horizon THEN
            SET TargetAngle TO Flat
            Sleep longer tonight
        ELSE IF CALL IsTooCloudy is TRUE THEN
            SET TargetAngle TO Flat
        ELSE
            SET Aim TO CALL AimAtSun(SunHeight, SunDirection)
            IF Aim is nothing (sun is behind the roof) THEN
                SET TargetAngle TO Flat
            ELSE
                SET Aim TO CALL Backtrack(Aim)
                SET TargetAngle TO CALL KeepInLimits(Aim)
            END IF
        END IF
    END IF
    CALL MovePanel(TargetAngle)
    Save SavedState
    CALL GoToSleep
    IF anything crashes THEN CALL GoToSleep anyway
END FUNCTION

FUNCTION CheckTime
    Read the time from the RTC
    IF RTC lost power OR 24 hours since last WiFi sync THEN
        TRY to connect to WiFi (give up after 10 seconds)
            Get the exact time from an internet time server
            Set the RTC to that time
            Save LastSync
        IF WiFi failed THEN try again in an hour
        Turn WiFi off
    END IF
    Set the board's clock from the RTC
    RETURN whether the clock can be trusted
END FUNCTION

FUNCTION FindSun
    Get today's date and the current UTC time
    Use the date, time, latitude, and longitude to calculate:
        SunHeight     (degrees above the horizon)
        SunDirection  (compass direction)
    RETURN SunHeight, SunDirection
END FUNCTION

FUNCTION IsTooCloudy
    Read the panel's power from the INA219 5 times and average it
    IF Tracking is ON AND power is below StopLevel THEN
        SET Tracking TO OFF
    ELSE IF Tracking is OFF AND power is above StartLevel THEN
        SET Tracking TO ON
    END IF
    RETURN (Tracking is OFF)
END FUNCTION

FUNCTION AimAtSun(SunHeight, SunDirection)
    Turn the sun's position into a direction relative to the roof
        (accounts for roof pitch and which way the roof faces)
    IF the sun is behind the roof THEN RETURN nothing
    SET Pan TO sun direction measured from straight down the roof
    SET Tilt TO how far to lean from flat to face the sun
    RETURN (Pan, Tilt)
END FUNCTION

FUNCTION Backtrack(Aim)
    IF panel width or row spacing isn't set THEN RETURN Aim
    SET Coverage TO PanelWidth / RowSpacing
    IF the panel's shadow would reach the next panel THEN
        Lean back toward flat just enough to stop the shading
    END IF
    RETURN Aim
END FUNCTION

FUNCTION KeepInLimits(Aim)
    IF the sun is outside the 180-degree pan range THEN
        Turn to the opposite side and tilt the other way
    END IF
    Convert to servo angles
    Clamp pan to 0-180 and tilt to 0-150
    RETURN (PanAngle, TiltAngle)
END FUNCTION

FUNCTION MovePanel(TargetAngle)
    IF already within 2 degrees of TargetAngle THEN RETURN
    Turn servo power ON with the load switch
    Move both servos in small steps from the last angle to TargetAngle
    Turn servo power OFF
    Remember the new angle
END FUNCTION

FUNCTION GoToSleep(Minutes)
    Set a wake-up alarm for Minutes from now
    Enter deep sleep (the board restarts at Main when it wakes)
END FUNCTION
```
