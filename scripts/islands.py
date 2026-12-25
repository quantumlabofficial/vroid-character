# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow", "numpy", "scipy"]
# ///
"""Split a VRoid guide into 1 mask per pattern piece.   uv run islands.py guide.png out-folder
In an exported guide the pieces are transparent and everything else, with the lines, is solid.
Most viewers show the guide as a black picture. Open guide-view.png in the out-folder instead: the pieces are white."""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage


def islands(guide, out, smallest=500):
    inside = np.asarray(Image.open(guide).convert("RGBA"))[..., 3] == 0
    if not inside.any():
        raise SystemExit("This picture has no see-through pieces, so it is not a guide. In VRoid, use Export Guide, not Export.")
    pad = np.pad(inside, 8)  # the closing must not eat pieces that touch the edge
    solid = ndimage.binary_closing(pad, iterations=2)[8:-8, 8:-8]  # closes the thin lines, not the gaps between pieces
    gaps, _ = ndimage.label(~solid)
    tiny = np.bincount(gaps.ravel()) < smallest  # specks where many lines meet
    solid |= tiny[gaps] & (gaps > 0)
    labels, _ = ndimage.label(solid)
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    Image.fromarray(inside.astype(np.uint8) * 255).save(out / "guide-view.png")
    found = {}
    for i, (ys, xs) in enumerate(ndimage.find_objects(labels), 1):
        mask = labels == i
        if mask.sum() < smallest:
            continue
        name = f"piece-{len(found) + 1:02d}"
        Image.fromarray(mask.astype(np.uint8) * 255).save(out / f"{name}.png")
        found[name] = dict(x=xs.start, y=ys.start, width=xs.stop - xs.start, height=ys.stop - ys.start)
    (out / "pieces.json").write_text(json.dumps(found, indent=1))
    return found


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    found = islands(*sys.argv[1:])
    print(len(found), "pieces saved in", sys.argv[2])
