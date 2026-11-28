### Printing

Print these from `cad/` in PLA:

| Part | File | Notes |
|---|---|---|
| Base casing (PRT-01) | `base_casing.stl` | Print with the open side up. Supports only if the hinge needs them. |
| Panel stand (PRT-03) | `panel_stand.stl` | Print flat. |
| Roof bracket | `roof_bracket.stl` | Print on its side for strength across the slope. |

Suggested settings: 0.2 mm layers, 3 walls, 20% infill. Use PETG or ASA for long-term outdoor use, since PLA softens in Texas summer heat.

### Assembly

1. Wire the electronics on a breadboard using the schematic and test the firmware before final assembly.
2. Move the circuit to perfboard so the servo motion doesn't shake connections loose.
3. Mount the Feather, bq24074, INA219, DS3231, TPS22917, and LiPo inside the base casing.
4. Mount the pan-tilt kit on top of the base casing, routing the servo wires through to the electronics bay.
5. Snap the panel stand onto the pan-tilt head and attach the solar panel, centered on the tilt axis so it's balanced.
6. Run the panel cable down to the INA219 through the screw-terminal adapters.
7. Close the hinged door and screw the base casing onto the roof bracket, angled to match the roof pitch.
8. Follow the calibration steps below to set the flat position and servo directions.
