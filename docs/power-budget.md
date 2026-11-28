# Power Budget

Does the tracker produce more energy than it uses? Location: 33.20° N, 96.64° W (North Texas).

## Daily energy use (3.7V LiPo)

| What | Current | Time per day | mAh/day |
|---|---|---|---|
| Deep sleep: Feather (~0.10 mA) + INA219 (0.70 mA) + DS3231 (0.11 mA) + charger/load switch (~0.01 mA) | 0.92 mA | 24 h | 22.1 |
| Awake, no WiFi: 60 wakes × 3 s (48 daytime every 15 min, 12 hourly at night) | ~50 mA | 3 min | 2.5 |
| Servo moves: 48 small moves × 1 s + 2 large sunrise/sunset moves × 3 s, both servos | ~500 mA | 54 s | 7.5 |
| WiFi time sync: once a day × 10 s | ~150 mA | 10 s | 0.4 |
| **Total** | | | **32.5 mAh ≈ 0.12 Wh** |

## Daily energy produced

Peak sun hours in the Dallas area: 5.4 h/day fixed, 7.6 h/day with dual-axis tracking.
The 2W panel is derated to 1.2W effective (60%), since the bq24074 isn't an MPPT charger and heat and wiring cost some power.

| Setup | Energy per day |
|---|---|
| Fixed panel | 1.2 W × 5.4 h = 6.5 Wh |
| Dual-axis tracking | 1.2 W × 7.6 h = 9.1 Wh |
| **Extra from tracking** | **+2.6 Wh/day (+41%)** |

## Result

- Tracking gains **2.6 Wh/day** and the whole system uses **0.12 Wh/day**, so the gain is about **22×** the total draw.
- The servo moves alone cost only 0.03 Wh/day, about 1% of the gain. Moving in small steps, the 2° deadband, and cutting servo power with the load switch keep this low.
- **Battery reserve:** 2000 mAh × 80% usable ÷ 32.5 mAh/day ≈ **49 days** with no sun.

## Biggest improvement

The INA219 draws 0.70 mA the entire time the board sleeps, which is 68% of daily use. Putting it in power-down mode (6 µA) before sleep would cut the total to about **15.8 mAh/day** and roughly double the battery reserve to about 100 days.

## Assumptions to verify on hardware

- Feather deep sleep (~100 µA) comes from Adafruit. Measure the real value with a multimeter in series with the battery.
- Servo current (~250 mA each while moving) is a typical SG90 value, not a datasheet value.
- Peak sun hours are regional averages. December will be lower, so log real INA219 readings during testing.
