# Schematic

- `general_diagram.png`: wiring diagram
- `.ms14`: Multisim source file

Adafruit boards aren't in Multisim's library, so each board is a hierarchical block labeled with its real pin names.

## Pin assignments

| Feather pin | Connects to |
|---|---|
| D5 | Pan servo signal |
| D6 | Tilt servo signal |
| D9 | Pololu switch ON (optional 10kΩ pull-down to GND) |
| SDA / SCL | INA219 and DS3231 (shared I2C bus) |
| 3V | INA219 VCC, DS3231 VIN |
| BAT | bq24074 LOAD_OUT |
| GND | Common ground |

## Power path

Solar panel → INA219 (VIN+ → VIN−) → bq24074 SOLAR_IN → LOAD_OUT → Feather and Pololu load switch → servos (470µF capacitor on the switched servo line)
