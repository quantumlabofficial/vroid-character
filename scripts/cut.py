# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow"]
# ///
"""Cut a drawing into parts.   uv run cut.py drawing.png parts.json out-folder
parts.json: {"face-front": [x, y, width, height], ...} in pixels of the drawing."""
import json, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageOps


def contact_sheet(parts):
    """1 picture with every part and its name, to look at them all at once."""
    cols, w, h = 6, 240, 260
    page = Image.new("RGB", (cols * w, -(-len(parts) // cols) * h), "#cccccc")
    d = ImageDraw.Draw(page)
    for i, (name, part) in enumerate(parts.items()):
        x, y = i % cols * w + 5, i // cols * h + 5
        k = min((w - 10) / part.width, (h - 30) / part.height)  # small color boxes grow, big parts shrink
        small = part.resize((max(1, round(part.width * k)), max(1, round(part.height * k))))
        page.paste(small, (x, y + 18))
        d.text((x, y), name, fill="black")
    return page


def cut(drawing, parts, out):
    im = ImageOps.exif_transpose(Image.open(drawing)).convert("RGBA")  # turns phone photos the right way up
    im = Image.alpha_composite(Image.new("RGBA", im.size, "white"), im).convert("RGB")
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    colors, saved = {}, {}
    for name, (x, y, w, h) in json.loads(Path(parts).read_text()).items():
        if x < 0 or y < 0 or w < 1 or h < 1 or x + w > im.width or y + h > im.height:
            raise SystemExit(f"{name}: [{x}, {y}, {w}, {h}] is outside the drawing ({im.width} x {im.height})")
        if name != Path(name).name:
            raise SystemExit(f"{name}: use a plain name without slashes, such as face-front")
        part = im.crop((x, y, x + w, y + h))
        part.save(out / f"{name}.png")
        saved[name] = part
        middle = part.crop((w // 3, h // 3, w - w // 3, h - h // 3))
        colors[name] = "%02x%02x%02x" % middle.resize((1, 1), Image.BOX).getpixel((0, 0))
    (out / "colors.json").write_text(json.dumps(colors, indent=1))
    if saved:
        contact_sheet(saved).save(out / "all-parts.png")
    return colors


if __name__ == "__main__":
    if len(sys.argv) != 4:
        raise SystemExit(__doc__)
    print(len(cut(*sys.argv[1:])), "parts saved in", sys.argv[3], "- look at all-parts.png")
