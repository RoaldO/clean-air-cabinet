"""Build the Printables upload package -> build/printables/ (`make printables`)."""

import shutil
from pathlib import Path

from build123d import export_step, export_stl

import main

CAD = Path(__file__).parent
DOCS = CAD.parent / "docs"
OUT = CAD / "build" / "printables"

# Every part is modelled in its print orientation, flat side on the bed.
PARTS = [
    main.duct_with_vent,
    main.protector_grill,
    main.filter_enclosure,
    main.flange_gasket,
    main.dust_cover,
    main.flange_cutting_template,
]
IMAGES = [
    "assembled-duct-and-filter.jpg",
    "printed-duct-parts.jpg",
    "filter-enclosure-heat-set-inserts.jpg",
    "cad-duct-exploded.png",
]


def build() -> None:
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    for make_part in PARTS:
        part = make_part()
        name = make_part.__name__
        export_stl(part, str(OUT / f"{name}.stl"))
        export_step(part, str(OUT / f"{name}.step"))
        print(f"wrote {name}.stl/.step")
    for image in IMAGES:
        shutil.copy(DOCS / "images" / image, OUT / image)
    shutil.copy(DOCS / "printables" / "clean-air-cabinet.md", OUT / "listing.md")


if __name__ == "__main__":
    build()
