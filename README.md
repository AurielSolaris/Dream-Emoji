# Dream Emojis v0.1.3

[Download the color TTF](https://github.com/AurielSolaris/Dream-Emoji/releases/latest/download/DreamEmojis.ttf) · [Browse the SVGs](svg/) · [PNG exports](png/) · [Metadata](metadata.json)

Dream Emojis is a custom subset of emoji designed for use across all personal projects by Auriel Solaris (Debaditya Malakar). Building the collection will take time. New designs will follow the needs of those projects, and the collection may never cover the full Unicode emoji set.

Dream Emojis uses bold contours and simple shapes that stay readable at small sizes. The collection has twelve base emojis and sixteen variants. Each of the twenty-eight designs has eight transparent PNGs, all embedded in one TrueType font.

## New in [v0.1.3](https://github.com/AurielSolaris/Dream-Emoji/releases/tag/v0.1.3)

| Smiling Face with Halo | Ophanim |
| --- | --- |
| ![Smiling Face with Halo](png/smiling-face-with-halo/smiling-face-with-halo-128.png) | ![Ophanim](png/ophanim/ophanim-128.png) |

😇 Smiling Face with Halo has blue eyes, a gold halo, and six wings. Ophanim has a blue central eye, two gold rings, and six wings. In Dream Emojis, Ophanim uses the private-use code point U+E040.

## New in [v0.1.2](https://github.com/AurielSolaris/Dream-Emoji/releases/tag/v0.1.2)

| Snowflake | Santa Claus | Mrs. Claus | Party Popper |
| --- | --- | --- | --- |
| ![Snowflake](png/snowflake/snowflake-128.png) | ![Santa Claus](png/santa-claus/santa-claus-128.png) | ![Mrs. Claus](png/mrs-claus/mrs-claus-128.png) | ![Party Popper](png/party-popper/party-popper-128.png) |

## New in [v0.1.1](https://github.com/AurielSolaris/Dream-Emoji/releases/tag/v0.1.1)

| Nerd face | Shyama | Purple horns | Red horns |
| --- | --- | --- | --- |
| ![Nerd face](png/nerd-face/nerd-face-128.png) | ![Shyama nerd face](png/nerd-face--shyama/nerd-face--shyama-128.png) | ![Purple horns](png/smiling-face-with-horns/smiling-face-with-horns-128.png) | ![Red horns](png/smiling-face-with-horns--red/smiling-face-with-horns--red-128.png) |

- 🤓 wears rectangular glasses and raises one index finger. Choose from seven colors, including Shyama blue.
- 😈 comes in purple and red. Enable stylistic set `ss10` to switch to red.

## Use the font

Download `DreamEmojis.ttf` from [GitHub Releases](https://github.com/AurielSolaris/Dream-Emoji/releases/latest). Install the downloaded font and choose **Dream Emojis** in an application with OpenType `sbix` color bitmap support. The font contains PNG strikes at 32, 48, 64, 92, 128, 256, 512 and 1024 pixels per em. Applications without compatible color rendering may display blank glyphs. Use the SVGs or PNGs there.

| Design | Unicode | UTF-8 bytes in hex | Stylistic set |
| --- | --- | --- | --- |
| ⚙️ Gear | U+2699 U+FE0F | E2 9A 99 EF B8 8F | Default |
| 💀 Skull | U+1F480 | F0 9F 92 80 | Default |
| 🗿 Moai | U+1F5FF | F0 9F 97 BF | Default |
| ❄️ Snowflake | U+2744 U+FE0F | E2 9D 84 EF B8 8F | Default |
| 🎅 Santa Claus | U+1F385 | F0 9F 8E 85 | Default |
| 🤶 Mrs. Claus | U+1F936 | F0 9F A4 B6 | Default |
| 🎉 Party Popper | U+1F389 | F0 9F 8E 89 | Default |
| Ophanim | U+E040 | EE 81 80 | Default |
| 😇 Smiling Face with Halo | U+1F607 | F0 9F 98 87 | Default |
| 🙂 Slightly smiling face | U+1F642 | F0 9F 99 82 | Default |
| Smile · Light | U+E010 | EE 80 90 | ss04 |
| Smile · Medium-light | U+E011 | EE 80 91 | ss05 |
| Smile · Medium | U+E012 | EE 80 92 | ss06 |
| Smile · Medium-dark | U+E013 | EE 80 93 | ss07 |
| Smile · Dark | U+E014 | EE 80 94 | ss08 |
| Smile · Shyama | U+E015 | EE 80 95 | ss09 |
| 😈 Smiling face with horns | U+1F608 | F0 9F 98 88 | Default |
| Smiling face with horns · Red | U+E020 | EE 80 A0 | ss10 |
| 🤓 Nerd face | U+1F913 | F0 9F A4 93 | Default |
| Nerd · Light | U+E030 | EE 80 B0 | ss04 |
| Nerd · Medium-light | U+E031 | EE 80 B1 | ss05 |
| Nerd · Medium | U+E032 | EE 80 B2 | ss06 |
| Nerd · Medium-dark | U+E033 | EE 80 B3 | ss07 |
| Nerd · Dark | U+E034 | EE 80 B4 | ss08 |
| Nerd · Shyama | U+E035 | EE 80 B5 | ss09 |
| Gear 30° | U+E001 | EE 80 81 | ss01 |
| Gear 60° | U+E002 | EE 80 82 | ss02 |
| Gear 90° | U+E003 | EE 80 83 | ss03 |

The font accepts both ⚙ and ⚙️. U+FE0F requests emoji presentation. Apply one stylistic set to the standard gear to preserve its meaning when copied. For example, use `font-feature-settings: "ss02"` for 60°. The private-use characters select variants directly in Dream Emojis. Other fonts may assign them different meanings.

### Nerd face

The raised index finger is part of the 🤓 glyph. The face and hand share the same tone. Select `ss04` through `ss09` for the same palette as 🙂. Edit `svg/nerd-face.svg` and rebuild to regenerate all six variants.

### Smile palette

The default 🙂 uses yellow. Select one of `ss04` through `ss09` on 🙂 to keep the underlying text intact. These six color choices are specific to Dream Emojis. Shyama is a deep blue inspired by depictions of Krishna. Shyama uses golden yellow (`#FFD54A`) for the eyes and mouth. The dark design uses ivory.

Edit `svg/slightly-smiling-face.svg` for the shared geometry and `characters.json` for each variant’s fill and ink. The build regenerates the six variant SVGs.

## Build from source

Install Python 3, the librsvg command-line tool `rsvg-convert`, and FontTools. From the project root run the following commands.

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install fonttools
python build.py
python compile_font.py
```

1. Edit the square artwork in `svg/`. Register each filename stem in [characters.json](characters.json). The compiler currently accepts a single code point with an optional U+FE0F. Multi-character sequences such as ZWJ families require additional shaping rules.
2. `build.py` renders each size directly from SVG and regenerates [metadata.json](metadata.json). For example, `svg/skull.svg` produces `png/skull/skull-32.png` through `png/skull/skull-1024.png`. Run `python build.py --clean` to remove PNGs under `png/` that no longer belong to the current build. Keep other artwork outside that directory.
3. `compile_font.py` reads **metadata.json** and the PNGs it references. It writes `fonts/DreamEmojis.ttf` locally, reopens it and checks every embedded PNG against its source bytes.

### Catalog and variants

The build copies the release number from `VERSION` into the catalog and the font compiler reads it from there. Use `metadata.json` as the input for font compilation and asset lookup. Manual edits are overwritten. Each design records the literal `text`, `unicode` code points, hexadecimal `utf8` bytes, `private_use` status, SVG path and a PNG path per size. For example, `emojis.gear.png["128"]` selects the default gear. Each base has a `variant_count` and a `variants` list. Global counts distinguish base emojis, variants, SVGs and PNGs.

Edit `svg/gear.svg` to update every rotation. The build regenerates `svg/gear-30.svg`, `svg/gear-60.svg` and `svg/gear-90.svg` and groups their exports under `png/gear/`. Other variants use the filename pattern `base--variant.svg`. Assign a distinct character and optional stylistic set in `characters.json`.

### Verify rendering

Use a system FreeType build with PNG support. Some bundled FreeType libraries lack this feature. On Linux, install the bindings against the system library in the active environment.

```sh
python -m pip install uharfbuzz
python -m pip install --no-binary=freetype-py freetype-py
python verify_font.py
```

The verifier checks UTF-8 mappings, HarfBuzz shaping, variant selection and FreeType color rendering at every size.

## License

Original Dream Emojis artwork and the compiled font use the [Apache License 2.0](LICENSE). Apple, Windows 10 and Huawei HarmonyOS are design references. Third-party materials in `.ref/` are excluded from the font, project license and version control.

Compiled TTF files are published as GitHub Release assets and excluded from Git. Each release tag identifies the source used to build its font.
