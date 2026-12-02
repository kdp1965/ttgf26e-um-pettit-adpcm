#!/usr/bin/env python3
"""layout_png.py GDS OUT.png [width] - a picture of a gf180mcu layout (klayout's Python module),
in the colours of the social preview: diffusion, poly and the three metals a micro tile routes on."""
import sys
import klayout.db as db
import klayout.lay as lay

LAYERS = [  # source, colour, stipple (0 solid, 1 hollow), in drawing order
    ("22/0", 0x12402c, 0),   # COMP
    ("30/0", 0x8a2a22, 0),   # Poly2
    ("34/0", 0x22b8e6, 9),   # Metal1
    ("36/0", 0xff4fd8, 5),   # Metal2
    ("42/0", 0x3ddc84, 6),   # Metal3
    ("35/0", 0xfff2a8, 0),   # Via1
    ("38/0", 0xffffff, 0),   # Via2
]
gds, out = sys.argv[1:3]
width = int(sys.argv[3]) if len(sys.argv) > 3 else 1200
view = lay.LayoutView()
view.load_layout(gds, True)
for it in list(view.each_layer()):
    pass
view.clear_layers()
for src, colour, stipple in LAYERS:
    p = lay.LayerProperties()
    p.source = src
    p.fill_color = p.frame_color = colour
    p.dither_pattern = stipple
    p.width = 1
    view.insert_layer(view.end_layers(), p)
view.set_config("background-color", "#05070f")
view.set_config("grid-visible", "false")
view.set_config("text-visible", "false")
view.max_hier()
box = view.active_cellview().cell.dbbox()
view.zoom_box(box)
view.save_image_with_options(out, width, int(width * box.height() / box.width()), 0, 0, 0, box, False)
print(out, box)
