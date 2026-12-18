"""Exercise actual shaping and bitmap selection for every catalog entry."""
import json
from pathlib import Path

import freetype
import uharfbuzz as hb

root = Path(__file__).resolve().parent
path = root / "fonts/DreamEmojis.ttf"
face = freetype.Face(str(path))
font = hb.Font(hb.Face(path.read_bytes()))
catalog = json.loads((root / "metadata.json").read_text(encoding="utf-8"))


def shape(text, features=None):
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(font, buf, features or {})
    return [g.codepoint for g in buf.glyph_infos]


count = 0
for entry in catalog["emojis"].values():
    for item in [entry, *entry["variants"]]:
        text = item["text"]
        assert bytes.fromhex(item["utf8"]).decode() == text
        gid = face.get_char_index(ord(text[0]))
        assert gid and shape(text) == [gid]
        if "feature" in item:
            assert shape(entry["text"], {item["feature"]: 1}) == [gid]
        for size in map(int, item["png"]):
            face.set_pixel_sizes(0, size)
            face.load_glyph(gid, freetype.FT_LOAD_COLOR)
            bitmap = face.glyph.bitmap
            assert (bitmap.width, bitmap.rows) == (size, size), (text,size,bitmap.width)
            assert bitmap.pixel_mode == freetype.FT_PIXEL_MODE_BGRA
            count += 1
print(f"Verified shaping and {count} color bitmaps")
