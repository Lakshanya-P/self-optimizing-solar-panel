# Design Decisions

Why the project is built the way it is, and what's original vs. borrowed.

## What I designed
- TODO: hybrid open-loop + power-sensing control logic
- TODO: pitched-roof aiming and roof bracket
- TODO: backtracking for low sun
- TODO: two-part enclosure with hinged electronics door

## What I used from others
- Adafruit Mini Pan-Tilt Kit (motion)
- NREL/NOAA solar position math (sun angles)
- Adafruit CircuitPython libraries

## Key decisions
| Decision | Options | Chose | Why |
|---|---|---|---|
| Light sensing | LDR vs. INA219 | | |
| Time source | DS3231 RTC vs. WiFi NTP | Both | RTC keeps time, and the Wifi corrects when available|
| Tracking axes | Single vs. dual | Dual | Fits with Pantilt component, allows for more accuracy|
| Electronics door | Sliding vs. hinged | Hinged | Easier access, less binding after printing |
