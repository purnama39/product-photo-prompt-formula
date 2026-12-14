#!/usr/bin/env python3
"""The Product Photo Prompt Formula — one reusable template plus a filled example."""

import os

TEMPLATE = (
    "Shoot [PRODUCT] as a hero shot: single item on [SURFACE], centered, filling 70% of frame. "
    "[LIGHT] from the upper left, soft shadow falling right. Background [BACKDROP]. "
    "Camera [ANGLE], [LENS] at f/[APERTURE], everything tack-sharp on the label. "
    "Style [STYLE], colors true to the packaging, no props, no text overlays."
)
EXAMPLE = (
    "Shoot a glass jar of chili crisp as a hero shot: single jar on raw oak, centered, filling 70% of frame. "
    "Window daylight from the upper left, soft shadow falling right. Background warm cream paper. "
    "Camera 15-degree top-down, 85mm macro, f/5.6, everything tack-sharp on the label. "
    "Style clean e-commerce, colors true to the packaging, no props, no text overlays."
)

TEXT = TEMPLATE + "\n\nExample: " + EXAMPLE

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w") as f:
    f.write(TEXT + "\n")
print(TEXT)
