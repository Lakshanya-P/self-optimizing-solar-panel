# CAD

Enclosure design (Prototype 2.5), modeled in Fusion 360.

## Files

| File | What it is |
|---|---|
| `Solarpanel System Enclosure.f3z` | Fusion 360 archive (editable source, includes linked parts) |
| `Solarpanel Enclosure_.step` | Full assembly; opens in any CAD program |
| `Solarpanel Enclosure_.stl` | Full assembly mesh (reference) |
| `Solarpanel Enclosure_.3mf` | Full assembly for slicers |
| `Solarpanel Enclosure Drawings.pdf` | Dimensioned drawing, sheet 1 |
| `Solarpanel Enclosure Drawings2.pdf` | Drawing, sheet 2 |

The assembly includes Adafruit's models of the solar panel (5366) and the
Mini Pan-Tilt Kit (1967) to check fit. Those parts are bought, not printed.

## Printed parts

| Part | Description |
|---|---|
| Base Casing (PRT-01) | 142 × 118 mm housing for the electronics, with a hinged access door |
| Panel Stand (PRT-03) | Snaps onto the pan-tilt head and holds the panel centered on the tilt axis |

To print, open the `.f3z` or `.step` in Fusion and export each printed body as
its own STL (right-click the body → Save As Mesh). Don't print the full-assembly
STL; it includes the panel and servos.

## Print settings

- 0.2 mm layers, 3 walls, 20% infill
- Base casing: print with the open side up; add supports only if the hinge needs them
- Panel stand: print flat
- PLA works for testing. Use PETG or ASA outdoors, since PLA softens in summer heat.
