"""Render Dream Emojis and rebuild the catalog."""
import argparse
import json
import subprocess
from pathlib import Path


SIZES = (32, 48, 64, 92, 128, 256, 512, 1024)


ROTATIONS = {f"gear-{angle}": angle for angle in (30, 60, 90)}


def build(root, clean=False):
    characters = json.loads((root / "characters.json").read_text(encoding="utf-8"))
    smile = root / "svg/slightly-smiling-face.svg"
    if smile.exists():
        template = smile.read_text()
        for stem, style in characters.items():
            if stem.startswith(smile.stem + "--") and "tone" in style:
                svg = template.replace("#ffca3d", style["fill"])
                svg = svg.replace('<g fill="#12141b">', f'<g fill="{style["ink"]}">')
                svg = svg.replace("face</title>", f'face ({style["tone"]})</title>')
                smile.with_name(stem + ".svg").write_text(svg)
    nerd = root / "svg/nerd-face.svg"
    if nerd.exists():
        template = nerd.read_text()
        for stem, style in characters.items():
            if stem.startswith(nerd.stem + "--") and "tone" in style:
                svg = template.replace("#ffcb32", style["fill"]).replace("#ffca3d", style["fill"])
                svg = svg.replace("#693109", style["ink"])
                if style["tone"] == "shyama":
                    svg = svg.replace("#713000", "#060d43")
                svg = svg.replace("Nerd face</title>", f'Nerd face ({style["tone"]})</title>')
                nerd.with_name(stem + ".svg").write_text(svg)
    gear = root / "svg/gear.svg"
    if gear.exists():
        original = gear.read_text()
        for stem, angle in ROTATIONS.items():
            rotated = original.replace("<title>Gear</title>", f"<title>Gear {angle}°</title>")
            start = rotated.index("<g ", rotated.index("</defs>"))
            rotated = rotated[:start] + f'<g transform="rotate({angle} 128 128)">\n' + rotated[start:]
            gear.with_name(stem + ".svg").write_text(rotated.replace("</svg>", "</g>\n</svg>"))
    sources = sorted((root / "svg").glob("*.svg"))
    output = root / "png"
    output.mkdir(exist_ok=True)
    entries = {s.stem: {"variants": []} for s in sources if "--" not in s.stem and s.stem not in ROTATIONS}
    for src in sources:
        base, sep, variant = src.stem.partition("--")
        if src.stem in ROTATIONS:
            base, sep, variant = "gear", "-", str(ROTATIONS[src.stem])
        if base not in entries or (sep and not variant):
            raise ValueError(f"Invalid variant or missing base for {src.name}")
        folder = output / (base if src.stem in ROTATIONS else src.stem)
        folder.mkdir(exist_ok=True)
        paths = {}
        for size in SIZES:
            png = folder / f"{src.stem}-{size}.png"
            png.write_bytes(subprocess.check_output([
                "rsvg-convert", "-w", str(size), "-h", str(size), str(src)
            ]))
            paths[str(size)] = png.relative_to(root).as_posix()
        pair = {"svg": src.relative_to(root).as_posix(), "png": paths}
        mapping = characters.get(src.stem)
        if mapping:
            text = mapping["text"]
            pair.update(mapping, unicode=" ".join(f"U+{ord(c):04X}" for c in text),
                        utf8=text.encode("utf-8").hex(" ").upper(),
                        private_use=0xE000 <= ord(text[0]) <= 0xF8FF)
        else:
            print(f"Missing characters.json entry for {src.stem}")
        if src.stem in ROTATIONS:
            pair["rotation_degrees"] = ROTATIONS[src.stem]
        if sep:
            entries[base]["variants"].append({"id": variant, **pair})
        else:
            entries[base].update(pair)
    for entry in entries.values():
        entry["variant_count"] = len(entry["variants"])
    expected = {root / path for entry in entries.values()
                for design in [entry, *entry["variants"]] for path in design["png"].values()}
    if clean and expected and not output.is_symlink():
        for file in output.rglob("*"):
            if file.is_file() and file.suffix.lower() == ".png" and file not in expected:
                print(f"Removing obsolete export {file}")
                file.unlink()
    counts = {"emoji": len(entries), "svg": len(sources),
              "png": len(expected),
              "variants": sum(e["variant_count"] for e in entries.values())}
    catalog = {"version": (root / "VERSION").read_text().strip(), "counts": counts, "emojis": entries}
    (root / "metadata.json").write_text(json.dumps(catalog, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return counts


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--clean", action="store_true", help="Remove unlisted PNGs under png/")
    print(build(Path(__file__).resolve().parent, clean=parser.parse_args().clean))
