# clean-air-cabinet

A clean-air cabinet for airbrushed / freshly painted workpieces: an ESP32-driven
extraction fan pulling through a printed duct and foam filter, controlled from
Home Assistant.

One project, three disciplines:

| Folder | What | Tooling |
|---|---|---|
| `cad/` | Parametric fan duct, filter enclosure, finger-guard grill, dust cover, gaskets, PCB enclosure | build123d (uv), exported as STL/3MF |
| `pcb/` | Carrier board for the ESP32 fan controller — 12 V in, PTC polyfuse, Recom R-78B5.0 buck to 5 V | KiCad |
| `firmware/` | Fan on/off + PWM speed + tach RPM readback, native HA API | ESPHome |

See `docs/2026-08-22-cleanaircabinet-design.md` for the full electronics design
(wiring, GPIO assignment, assumptions) and `cad/` for the material rationale
(PETG over PETG-CF).
The PCB enclosure (box + snap-on lid, sized from the KiCad file) is described in
`docs/pcb-enclosure.md`; test-print plan in `docs/pcb-enclosure-testprints.md`.

Open work: [`TODO.md`](TODO.md).

The fan duct, grill, filter enclosure, gasket, dust cover and cutting template are on
[Printables](https://www.printables.com/model/1959370). `cd cad && make printables` builds
the upload package; listing text: [`docs/printables/clean-air-cabinet.md`](docs/printables/clean-air-cabinet.md).
The PCB enclosure is not in there yet: it has not been test-printed.

## Physical build status (2026-08-28)

Printed and assembled onto a repurposed storage bin; fan runs quietly at ~30–35 %.
Firmware MVP works (on/off + speed from HA, RPM readback). Environmental sensors
deferred — solvent vapour and paint aerosol degrade the candidate sensors.

## Photos

| | |
|---|---|
| ![Assembled duct and filter on the bin lid](docs/images/assembled-duct-and-filter.jpg) | ![Printed duct parts: grill, dust cover, flanges](docs/images/printed-duct-parts.jpg) |
| Fan duct and filter enclosure mounted on the bin lid | Duct with finger-guard grill, dust cover and flange gaskets |
| ![Filter enclosure with heat-set inserts](docs/images/filter-enclosure-heat-set-inserts.jpg) | ![Exploded CAD view of the duct](docs/images/cad-duct-exploded.png) |
| Filter enclosure with brass heat-set inserts | Exploded build123d view: dust cover, grill, duct, flange |
| ![PCB front copper](docs/images/pcb-front-copper.png) | ![PCB back copper](docs/images/pcb-back-copper.png) |
| Carrier PCB, front copper | Carrier PCB, back copper |

## Firmware setup

```bash
cd firmware
make secrets                 # sops -d secrets.enc.yaml > secrets.yaml
make run                     # esphome run: first flash over USB, then OTA
```

## License

[CC BY-NC-SA 4.0](LICENSE).
