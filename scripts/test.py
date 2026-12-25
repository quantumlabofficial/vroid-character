# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow", "numpy", "scipy"]
# ///
"""Self-check for the 3 scripts, on pictures it draws itself.   uv run scripts/test.py"""
import json, tempfile
from pathlib import Path
from PIL import Image, ImageDraw
from cut import cut
from grid import grid
from islands import islands


def must_stop(script, *args):
    try:
        script(*args)
    except SystemExit:
        return
    raise AssertionError(f"{script.__name__} must stop on wrong input")


with tempfile.TemporaryDirectory() as t:
    t = Path(t)
    im = Image.new("RGB", (300, 200), "white")
    ImageDraw.Draw(im).rectangle([100, 50, 199, 149], fill="#ff4700")
    im.save(t / "d.png")
    (t / "p.json").write_text(json.dumps({"jacket": [100, 50, 100, 100]}))
    assert cut(t / "d.png", t / "p.json", t / "parts") == {"jacket": "ff4700"}
    assert Image.open(t / "parts/jacket.png").size == (100, 100)
    page = Image.open(t / "parts/all-parts.png").convert("RGB")
    assert page.size == (1440, 260) and page.getpixel((55, 73)) == (255, 71, 0)  # the part is on the overview
    clear = Image.new("RGBA", (300, 200), (0, 0, 0, 0))  # a see-through background must become white, not black
    clear.save(t / "clear.png")
    assert cut(t / "clear.png", t / "p.json", t / "parts") == {"jacket": "ffffff"}
    turned = Image.new("RGB", (200, 300), "white")  # a phone photo: stored sideways, with a note to turn it
    ImageDraw.Draw(turned).rectangle([50, 100, 149, 199], fill="#ff4700")
    note = Image.Exif()
    note[274] = 6
    turned.save(t / "photo.png", exif=note)
    assert cut(t / "photo.png", t / "p.json", t / "parts") == {"jacket": "ff4700"}
    for bad in ({"off": [250, 50, 100, 100]}, {"left/eye": [0, 0, 50, 50]}):  # outside the drawing, slash in the name
        (t / "bad.json").write_text(json.dumps(bad))
        must_stop(cut, t / "d.png", t / "bad.json", t / "parts")
    must_stop(grid, 8, 8)
    must_stop(islands, t / "d.png", t / "not-a-guide")
    g = grid(1024, 1024)
    assert g.size == (1024, 1024) and len({g.getpixel((c * 64 + 60, 60)) for c in range(16)}) == 16
    assert grid(1024, 256).size == (1024, 256)  # eyelash textures are this wide
    guide = Image.new("RGBA", (400, 400), "black")
    d = ImageDraw.Draw(guide)
    d.rectangle([0, 0, 149, 149], fill=(0, 0, 0, 0))
    d.rectangle([158, 0, 190, 149], fill=(0, 0, 0, 0))  # 8 px from the first piece: must stay separate
    d.rectangle([200, 200, 379, 299], fill=(0, 0, 0, 0))
    d.line([200, 200, 379, 299], fill="black")  # a line of the guide across a piece must not split it
    d.ellipse([60, 60, 74, 74], fill="black")  # a speck where many lines meet: the mask must have no hole
    guide.save(t / "guide.png")
    found = islands(t / "guide.png", t / "masks")
    assert [(p["width"], p["height"]) for p in found.values()] == [(150, 150), (33, 150), (180, 100)], found
    assert Image.open(t / "masks/piece-01.png").getpixel((67, 67)) == 255
print("ok")
