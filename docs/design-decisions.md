# Design Decisions

Why the project is built the way it is, and what's original vs. borrowed.

## What I designed
- Hybrid control logic: calculated sun position, plus a power-based cloudy-day lockout
- Pitched-roof aiming: converts the sun's position into the roof's frame using roof pitch and facing
- Backtracking at low sun so panels don't shade their neighbors
- Power-saving cycle: deep sleep between moves, servos fully unpowered by a load switch
- Two-part 3D-printed enclosure (snap-on panel stand + base casing) with a hinged electronics door
- Pitched-roof mounting: the base sits flush on the roof and the software compensates for roof pitch and direction, so no angled bracket is needed

## What I used from others
- Adafruit Mini Pan-Tilt Kit (motion)
- Adafruit CircuitPython libraries: `adafruit_motor`, `adafruit_ina219`, `adafruit_ds3231`, `adafruit_ntp`
- Solar position equations from the Astronomical Almanac (low-precision version)
- Backtracking formula from standard single-axis tracker models (e.g. pvlib)

## Key decisions
| Decision | Options | Chose | Why |
|---|---|---|---|
| Light sensing | LDR vs. INA219 | INA219 | Measures the power the panel actually makes, not just brightness |
| Time source | DS3231 RTC vs. WiFi NTP | Both | RTC works with no WiFi; WiFi corrects it once a day when available |
| Tracking axes | Single vs. dual | Dual | Matches the pan-tilt kit; points straight at the sun |
| Pan range | 180° vs. 360° | 180° + tilt flip | Kit servos only pan 180°; tilting the other way covers the rest |
| Electronics door | Sliding vs. hinged | Hinged | Easier access, less binding after printing |
| Roof mounting | Angled bracket vs. flush mount + software | Flush mount | aim_at_sun converts sun position into the roof's frame, so one design works on any roof pitch |
