# Pitched-Roof Solar Tracker

A low-cost, self-powered solar tracker designed for pitched residential roofs.
An ESP32-S3 Feather calculates where the sun is from the date, time, and location,
checks whether there's enough light to be worth moving, and aims a small solar
panel with a pan-tilt mechanism. Between moves it deep-sleeps to save power.

> Status: design phase. Firmware is being written module by module from the pseudocode.

## Why

Sun-tracking panels collect more energy than fixed ones, but commercial trackers are
expensive, heavy, and built for ground-mounted solar farms. Small trackers also often
use more energy moving than they gain. This project aims to fix both problems for homes.

## How it works

Every 10–15 minutes the board wakes up and:

1. Checks that its clock is accurate (`CheckTime`)
2. Calculates the sun's height and direction (`FindSun`)
3. If the sun is down or it's too cloudy, lays the panel flat
4. Otherwise aims at the sun, adjusted for roof pitch (`AimAtSun`)
5. Tilts back at low sun angles to avoid shading neighbors (`Backtrack`)
6. Clamps the angle to what the servos can reach (`KeepInLimits`)
7. Powers the servos, moves, powers them off (`MovePanel`)
8. Saves its state and goes back to deep sleep (`GoToSleep`)

See [`docs/pseudocode.md`](docs/pseudocode.md) and the flowchart in [`docs/`](docs/).

## Repo layout

| Folder | What's in it |
|---|---|
| `firmware/` | CircuitPython code that runs on the Feather |
| `cad/` | Fusion 360, STEP, and STL files for the enclosure and mounts |
| `schematic/` | Wiring schematic and pin assignments |
| `docs/` | BOM, pseudocode, design decisions, flowchart, images |
| `tests/` | Logic tests that run on a PC with fake sensor data |

## Hardware

Full list with links and prices: [`docs/BOM.md`](docs/BOM.md)

- Adafruit ESP32-S3 Feather (CircuitPython)
- Adafruit bq24074 USB/DC/Solar LiPo charger
- Voltaic 6V 2W ETFE solar panel
- 3.7V 2000 mAh LiPo
- Adafruit Mini Pan-Tilt Kit (2 micro servos)
- INA219 current sensor (measures panel power, used as the light sensor)
- TPS22917 load switch (cuts servo power during sleep)
- DS3231 RTC *(or WiFi time sync, see `config.py`)*

## Build instructions

_Coming soon:_ wiring, printing, assembly, and flashing steps.

### Flashing the firmware

1. Install CircuitPython on the Feather ([guide](https://learn.adafruit.com/adafruit-esp32-s3-feather))
2. Copy the needed libraries from the Adafruit bundle into `CIRCUITPY/lib`:
   `adafruit_motor`, `adafruit_ina219`, `adafruit_ds3231`, `adafruit_register`
3. Copy everything in `firmware/` to the root of the `CIRCUITPY` drive
4. Edit `config.py` with your latitude, longitude, and roof pitch

## Configuration

All settings live in `firmware/config.py`: location, roof pitch, sleep interval,
cloud thresholds, servo limits, and pin assignments.

# Schematic

- `schematic.png`: wiring diagram
- `.ms14`: Multisim source file

Adafruit boards aren't in Multisim's library, so each board is a hierarchical block labeled with its real pin names.

## Pin assignments

| Feather pin | Connects to |
|---|---|
| D5 | Pan servo signal |
| D6 | Tilt servo signal |
| D9 | TPS22917 ON (10kΩ pull-down to GND) |
| SDA / SCL | INA219 and DS3231 (shared I2C bus) |
| 3V | INA219 VCC, DS3231 VIN |
| BAT | bq24074 LOAD_OUT |
| GND | Common ground |

## Power path

Solar panel → INA219 (VIN+ → VIN−) → bq24074 SOLAR_IN → LOAD_OUT → Feather and TPS22917 → servos (470µF capacitor on the switched servo line)
