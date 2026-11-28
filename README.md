# Pitched-Roof Solar Tracker

A low-cost, self-powered solar tracker designed for pitched residential roofs.
An ESP32-S3 Feather calculates where the sun is from the date, time, and location,
checks whether there's enough light to be worth moving, and aims a small solar
panel with a pan-tilt mechanism. Between moves it deep-sleeps to save power.

> Status: design phase. Firmware is complete and passes logic tests; hardware build is next.

![Wiring schematic](schematic/general_diagram.png)
![CAD Enclosure](cad/cad_image.png)

## Why

Sun-tracking panels collect more energy than fixed ones, but commercial trackers are
expensive, heavy, and built for ground-mounted solar farms. Small trackers also often
use more energy moving than they gain. This project aims to fix both problems for homes.

According to the [power budget](docs/power-budget.md), tracking gains about 2.6 Wh/day
in North Texas while the whole system uses about 0.12 Wh/day.

## How it works

Every 15 minutes during the day (hourly at night) the board wakes up and:

1. Checks that its clock is accurate (`CheckTime`)
2. Calculates the sun's height and direction (`FindSun`)
3. If the sun is down or it's too cloudy, lays the panel flat
4. Otherwise aims at the sun, adjusted for roof pitch (`AimAtSun`)
5. Tilts back at low sun angles to avoid shading neighbors (`Backtrack`)
6. Clamps the angle to what the servos can reach (`KeepInLimits`)
7. Powers the servos, moves, powers them off (`MovePanel`)
8. Saves its state and goes back to deep sleep (`GoToSleep`)

See [`docs/pseudocode.md`](docs/pseudocode.md) for the full logic.

## Repo layout

| Folder | What's in it |
|---|---|
| [`firmware/`](firmware/) | CircuitPython code that runs on the Feather |
| [`cad/`](cad/) | Fusion 360 archive, STEP, STL, 3MF, and dimensioned drawings of the enclosure |
| [`schematic/`](schematic/) | Multisim schematic (`.ms14`), PDF, image, and pin assignments |
| [`docs/`](docs/) | BOM (markdown + spreadsheet), power budget, pseudocode, design decisions |
| [`tests/`](tests/) | Logic tests that run on a PC with fake sensor data |

## Hardware

Full list with links and prices: [`docs/BOM.md`](docs/BOM.md). Total: **$158.33** including shipping.

- Adafruit ESP32-S3 Feather (CircuitPython)
- Adafruit bq24074 USB/DC/Solar LiPo charger
- Voltaic 6V 2W ETFE solar panel
- 3.7V 2000 mAh LiPo
- Adafruit Mini Pan-Tilt Kit (2 SG90 micro servos)
- INA219 current sensor (measures panel power, used as the light sensor)
- Pololu MOSFET load switch (cuts servo power during sleep)
- DS3231 RTC, corrected daily by WiFi time sync

## Build instructions

### 1. Wiring

Full schematic: [`schematic/finalschematic.pdf`](schematic/finalschematic.pdf).
Pin assignments: [`schematic/README.md`](schematic/README.md).

- **Power:** Solar panel → INA219 (VIN+ → VIN−) → bq24074 SOLAR_IN. The LiPo plugs into BATT. LOAD_OUT powers the Feather's BAT pin and the TPS22917.
- **Servos:** The Pololu switch's VOUT powers both servos, with a 470µF capacitor across the servo power line. D9 switches it on; a 10kΩ pull-down keeps it off during sleep and boot. Pan signal on D5, tilt on D6. Leave its slide switch in OFF so D9 controls it.
- **Sensors:** The INA219 and DS3231 share the I2C bus (SDA/SCL, STEMMA QT) and run from the Feather's 3V pin.
- **Ground:** Everything shares one common ground.

Prototype on a breadboard, then move to perfboard so connections don't shake loose when the servos move.

### 2. Printing

The enclosure (Prototype 2.5) has two printed parts: the **Base Casing (PRT-01)**, which
holds the electronics behind a hinged door, and the **Panel Stand (PRT-03)**, which
snaps onto the pan-tilt head. Dimensions are in the
[drawings](cad/Solarpanel%20Enclosure%20Drawings.pdf). Print details: [`cad/README.md`](cad/README.md).

### 3. Assembly

1. Wire the electronics on a breadboard using the schematic and test the firmware before final assembly.
2. Move the circuit to perfboard so servo motion doesn't shake connections loose.
3. Mount the Feather, bq24074, INA219, DS3231, Pololu load switch, and LiPo inside the base casing.
4. Mount the pan-tilt kit on top of the base casing, routing the servo wires into the electronics bay.
5. Snap the panel stand onto the pan-tilt head and attach the solar panel, centered on the tilt axis so it's balanced.
6. Run the panel cable down to the INA219 through the screw-terminal adapters.
7. Close the hinged door.
8. Follow the calibration steps below to set the flat position and servo directions.

### 4. Flashing the firmware

1. Install CircuitPython on the Feather ([guide](https://learn.adafruit.com/adafruit-esp32-s3-feather))
2. Download the [Adafruit CircuitPython library bundle](https://circuitpython.org/libraries)
   and copy these into `CIRCUITPY/lib`:
   `adafruit_motor`, `adafruit_ina219`, `adafruit_ds3231`, `adafruit_register`, `adafruit_ntp`
3. Copy everything in `firmware/` to the root of the `CIRCUITPY` drive
4. Create `settings.toml` on the `CIRCUITPY` drive with your WiFi:
   ```
   CIRCUITPY_WIFI_SSID = "your network"
   CIRCUITPY_WIFI_PASSWORD = "your password"
   ```
5. Edit `config.py` with your latitude, longitude, roof pitch, and roof direction

### 5. Calibrating

1. Watch the serial output in VS Code or Mu. Each wake prints the sun's position,
   panel power, and the servo angles.
2. If the panel turns or tilts the wrong way, flip `PAN_DIRECTION` or `TILT_DIRECTION` to `-1`.
3. Set `PAN_CENTER` and `TILT_FLAT` so the panel lies flat facing down the roof.
4. Log panel power in full sun and in shade, then set `STOP_LEVEL_W` and `START_LEVEL_W` between them.

## Configuration

All settings live in `firmware/config.py`: location, roof pitch, sleep interval,
time source, cloud thresholds, backtracking spacing, servo limits, and pins.

## Testing

The logic runs on a PC too. From the repo folder:

    python -m unittest discover tests
