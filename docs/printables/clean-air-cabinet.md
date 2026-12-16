---
# Printables listing for the fan duct and filter. `make printables` (in cad/) copies this file,
# the STL/STEP files and the photos to cad/build/printables/. Text below the front matter is
# the description, in English (Printables audience).
name: Clean-air cabinet for painted parts - 80 mm fan duct with filter for a storage bin
license: Creative Commons — Attribution — Noncommercial — Share Alike (CC BY-NC-SA 4.0)
category: Hobby & Makers > Other Ideas
tags: [airbrush, dust, fan, 80mm, filter, duct, storagebox, miniatures, painting, esp32, esphome, homeassistant]
---

Freshly painted parts collect dust while they dry. These parts turn a plastic storage bin
into a ventilated cabinet for them: a duct for an 80 mm PC fan bolts onto the lid, with a
filter on the other side of it. I use it for airbrushed workpieces. At 30–35% fan speed it
runs quietly.

## Parts

| File | Qty | Material | Size | What it is |
|---|---|---|---|---|
| `duct_with_vent.stl` | 1 | PETG | 100 × 100 × 42 mm | duct, from a square flange to the round fan opening |
| `protector_grill.stl` | 1 | PETG | 85 × 85 × 12 mm | finger guard, sits on top of the fan |
| `filter_enclosure.stl` | 1 | PETG | 100 × 100 × 22 mm | holds a 20 mm thick filter mat |
| `flange_gasket.stl` | 1 | TPU | 100 × 100 × 1.5 mm | seal between the two flanges |
| `dust_cover.stl` | 1 | PETG | 90 × 90 × 12 mm | cap over the grill when the fan is off |
| `flange_cutting_template.stl` | 1 | anything | 100 × 100 × 2 mm | marks the opening and the holes on the lid |

STEP files are included too.

## Hardware

- 80 × 80 × 25 mm PC fan (mine: Arctic P8 Max, 4-pin PWM)
- 16 × M3 heat-set insert for a 4.0 mm hole, at most 5 mm long: 12 in the filter enclosure, 4 in the duct
- 4 × M3 × 30 screw for the fan and grill
- 12 × M3 screw for the flanges. Length: the thickness of your lid + 3.5 mm (flange and gasket) + about 5 mm
- Filter mat, 80 × 80 mm, about 20 mm thick
- A storage bin with a flat area of at least 100 × 100 mm in the lid

## Printing

- PETG. I chose it over carbon-filled PETG because the thin bars, ribs and walls need toughness more than stiffness.
- 0.4 mm nozzle, 0.2 mm layers, 2 perimeters, 15% gyroid.
- Print every part as it comes out of the file: flat side on the bed.
- Everything fits a 180 × 180 mm bed.

## Assembly

1. Tape the cutting template to the lid. Mark the square opening and the 12 holes, then cut and drill.
2. Melt the inserts into the filter enclosure and into the four corners of the duct.
3. Put the filter mat in the filter enclosure. The ribs at the bottom hold it.
4. Put the duct on the outside of the lid and the filter enclosure on the inside, with the gasket in between. Bolt them together through the lid.
5. Lay the fan in the duct and put the grill on top. Four long screws go through the grill and the fan into the duct.

There is a gap of about 5 mm between the duct and the grill. That is how it is designed: the
fan is 25 mm thick and the two rims cover 10 mm each. The fan cable comes out there.

## Good to know

- The filter catches dust and not solvent vapour. Use the cabinet in a ventilated room.
- A PC fan is not explosion-proof. I would not use this while spraying, or with flammable solvents.
- The bars of the grill are 6 mm apart. I have not tested the grill against a safety standard, so keep children away from the running fan.

## Fan control

The fan works on any 12 V supply. Mine is driven by an ESP32 with ESPHome: on/off, speed and
RPM readback in Home Assistant. The firmware and the KiCad files of the carrier board are in
the repository.

## Source

The model is parametric (build123d, Python), so you can change the filter thickness, flange
or wall thickness. Source, firmware and electronics:
https://github.com/RoaldO/clean-air-cabinet
