# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow"]
# ///
"""Cut a drawing into parts.   uv run cut.py drawing.png parts.json out-folder
parts.json: {"face-front": [x, y, width, height], ...} in pixels of the drawing."""
import json, sys
from pathlib import Path
from PIL import Image, ImageOps


def cut(drawing, parts, out):
    im = ImageOps.exif_transpose(Image.open(drawing)).convert("RGBA")  # turns phone photos the right way up
    im = Image.alpha_composite(Image.new("RGBA", im.size, "white"), im).convert("RGB")
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    colors = {}
    for name, (x, y, w, h) in json.loads(Path(parts).read_text()).items():
        if x < 0 or y < 0 or w < 1 or h < 1 or x + w > im.width or y + h > im.height:
            raise SystemExit(f"{name}: [{x}, {y}, {w}, {h}] is outside the drawing ({im.width} x {im.height})")
        if name != Path(name).name:
            raise SystemExit(f"{name}: use a plain name without slashes, such as face-front")
        part = im.crop((x, y, x + w, y + h))
        part.save(out / f"{name}.png")
        middle = part.crop((w // 3, h // 3, w - w // 3, h - h // 3))
        colors[name] = "%02x%02x%02x" % middle.resize((1, 1), Image.BOX).getpixel((0, 0))
    (out / "colors.json").write_text(json.dumps(colors, indent=1))
    return colors


if __name__ == "__main__":
    if len(sys.argv) != 4:
        raise SystemExit(__doc__)
    print(len(cut(*sys.argv[1:])), "parts saved in", sys.argv[3])
