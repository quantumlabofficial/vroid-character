# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow"]
# ///
"""Make a numbered grid to import as a texture.   uv run grid.py out.png width [height]
16 cells along the longer side, letters across, numbers down. The small arrow points to the top of the texture, so you can see a turned or mirrored piece."""
import colorsys, sys
from PIL import Image, ImageDraw, ImageFont

CELLS = 16


def grid(w, h):
    if min(w, h) < 1 or max(w, h) < 64:
        raise SystemExit(f"{w} x {h} is too small: the longer side must be at least 64 pixels")
    cell = max(w, h) // CELLS
    im = Image.new("RGB", (w, h), "white")
    d = ImageDraw.Draw(im)
    font = ImageFont.load_default(size=cell * 0.38)
    cols, rows = -(-w // cell), -(-h // cell)
    for r in range(rows):
        for c in range(cols):
            x, y, light = c * cell, r * cell, 0.82 - 0.5 * r / max(1, rows - 1)
            fill = tuple(round(v * 255) for v in colorsys.hls_to_rgb(c / cols, light, 0.75))
            ink = "black" if fill[0] * 0.3 + fill[1] * 0.59 + fill[2] * 0.11 > 128 else "white"
            d.rectangle([x, y, x + cell - 1, y + cell - 1], fill=fill, outline="black", width=max(1, cell // 64))
            d.text((x + cell / 2, y + cell * 0.6), f"{chr(65 + c)}{r + 1}", font=font, fill=ink, anchor="mm")
            ax, ay, s = x + cell * 0.22, y + cell * 0.1, cell * 0.09
            d.polygon([(ax, ay), (ax - s, ay + 1.6 * s), (ax + s, ay + 1.6 * s)], fill=ink)
    return im


if __name__ == "__main__":
    if len(sys.argv) not in (3, 4):
        raise SystemExit(__doc__)
    w = int(sys.argv[2])
    grid(w, int(sys.argv[3]) if len(sys.argv) == 4 else w).save(sys.argv[1])
    print("saved", sys.argv[1])
