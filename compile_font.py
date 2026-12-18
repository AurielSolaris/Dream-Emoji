"""Build an sbix color TTF directly from the generated catalog."""
import json
from pathlib import Path

from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont, newTable
from fontTools.ttLib.tables.sbixGlyph import Glyph
from fontTools.ttLib.tables.sbixStrike import Strike


def compile_font(root):
    catalog = json.loads((root / "metadata.json").read_text(encoding="utf-8"))
    version = catalog["version"]
    if version != (root / "VERSION").read_text().strip():
        raise ValueError("Run build.py to refresh metadata.json before compiling")
    major, minor, patch = map(int, version.split("."))
    revision = f"{major}.{minor}{patch:02d}"
    glyphs, cmap, selectors, features = {}, {}, [], {}
    for base, entry in catalog["emojis"].items():
        for item in [entry, *entry["variants"]]:
            name = Path(item["svg"]).stem
            text = item.get("text", "")
            if len(text) != 1 and not (len(text) == 2 and text.endswith("\ufe0f")):
                raise ValueError(f"{name} needs one character with optional VS16")
            cp = ord(text[0])
            if cp in cmap or name in glyphs:
                raise ValueError(f"Duplicate mapping for {name}")
            glyphs[name] = item
            cmap[cp] = name
            if len(text) == 2:
                selectors.append((cp, 0xFE0F, None))
            if "feature" in item:
                features.setdefault(item["feature"], []).append(f"sub {base} by {name};")

    fb = FontBuilder(1024, isTTF=True)
    fb.font["head"].fontRevision = float(revision)
    order = [".notdef", "space", *glyphs]
    fb.setupGlyphOrder(order)
    fb.setupCharacterMap({32: "space", **cmap}, uvs=selectors or None)
    fb.setupGlyf({name: TTGlyphPen(None).glyph() for name in order})
    fb.setupHorizontalMetrics({name: (512 if name == "space" else 1024, 0) for name in order})
    fb.setupHorizontalHeader(ascent=896, descent=-128)
    fb.setupNameTable(dict(familyName="Dream Emojis", styleName="Regular",
                           fullName="Dream Emojis Regular", psName="DreamEmojis-Regular",
                           uniqueFontIdentifier=f"{revision};DreamEmojis-Regular",
                           version=f"Version {revision} ({version})",
                           licenseDescription="Apache License, Version 2.0",
                           licenseInfoURL="https://www.apache.org/licenses/LICENSE-2.0"))
    fb.setupOS2(sTypoAscender=896, sTypoDescender=-128, usWinAscent=896, usWinDescent=128, fsType=0)
    fb.setupPost()
    rules = "\n".join(f"feature {tag} {{ {' '.join(subs)} }} {tag};" for tag, subs in features.items())
    if rules:
        addOpenTypeFeaturesFromString(fb.font, rules)

    table = fb.font["sbix"] = newTable("sbix")
    sizes = sorted(map(int, next(iter(glyphs.values()))["png"]))
    for size in sizes:
        strike = table.strikes[size] = Strike(ppem=size)
        for name, item in glyphs.items():
            data = (root / item["png"][str(size)]).read_bytes()
            strike.glyphs[name] = Glyph(glyphName=name, originOffsetY=-round(size / 8),
                                         graphicType="png ", imageData=data)
    target = root / "fonts/DreamEmojis.ttf"
    target.parent.mkdir(exist_ok=True)
    fb.save(target)
    with TTFont(target) as font:
        for cp, name in cmap.items():
            assert font.getBestCmap()[cp] == name
            for size, path in glyphs[name]["png"].items():
                embedded = font["sbix"].strikes[int(size)].glyphs[name]
                assert embedded.imageData == (root / path).read_bytes()
    print(f"{target}: {len(glyphs)} designs, {len(sizes)} sizes")


if __name__ == "__main__":
    compile_font(Path(__file__).resolve().parent)
