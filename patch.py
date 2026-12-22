# Copyright (c) 2026, Blackrobe
# SPDX-License-Identifier: OFL-1.1-no-RFN
"""Create local emoji-fallback copies of Iosevka Term Nerd Font Propo."""
import argparse
from io import BytesIO
from pathlib import Path

from fontTools.ttLib import TTFont, TTLibError

# Fixed intersection observed in the two 3.5.1 families and Segoe UI Emoji.
# The optional Plus set also affects the seven plain-text forms.
FACES = (
    "⌚⌛⏩⏪⏫⏬⏰⏳◽◾⚡⚪⚫✅❌❎➰➿⬛⬜⭐⭕🃏🆎🆑🆒🆓🆔🆕🆖🆗🆘🆙🆚"
    "🌑🌒🌓🌔🌕🌖🌗🌘🍷🔔🕐🕑🕒🕓🕔🕕🕖🕗🕘🕙🕚🕛🕜🕝🕞🕟🕠🕡🕢🕣🕤🕥🕦🕧🖤😐😶🙁🙂🙃🤍"
)
REMOVE = frozenset(map(ord, FACES))
PLUS_REMOVE = REMOVE.union(map(ord, "⚠❤☀⚙⏱☑❄"))
FAMILIES = {
    "IosevkaTerm": "Iosevka Term Emoji",
    "IosevkaTermSlab": "Iosevka Term Slab Emoji",
}
PLUS_FAMILIES = {
    "IosevkaTerm": "Iosevka Term Emoji Plus",
    "IosevkaTermSlab": "Iosevka Slab Emoji Plus",
}


def transform(font, *, plus=False):
    names = font["name"]
    prefix = next((p for p in FAMILIES if names.getBestFamilyName() ==
                   p + " Nerd Font Propo"), None)
    if not prefix or "fvar" in font or "glyf" not in font:
        raise ValueError("expected a static Iosevka Term [Slab] Nerd Font Propo TTF")
    family = (PLUS_FAMILIES if plus else FAMILIES)[prefix]
    remove = PLUS_REMOVE if plus else REMOVE
    if not remove.issubset(font.getBestCmap()):
        raise ValueError("unexpected emoji coverage, use Nerd Fonts 3.5.1 originals")
    for table in font["cmap"].tables:
        if table.format == 14:
            if any(c in remove for pairs in table.uvsDict.values() for c, _ in pairs):
                raise ValueError("unsupported variation sequences")
        elif table.isUnicode():
            for code in remove:
                table.cmap.pop(code, None)

    for record in names.names:
        if record.nameID not in (1, 3, 4, 6, 16):
            continue
        original = record.toUnicode()
        value = original.replace(prefix + " Nerd Font Propo", family)
        value = value.replace(prefix + " NFP", family)
        value = value.replace(prefix + "NFP", family.replace(" ", ""))
        if original == value:
            raise ValueError("unrecognized naming scheme")
        record.string = value.encode(record.getEncoding())
    return family


def patch(source, output, *, plus=False):
    with TTFont(source, recalcTimestamp=False, recalcBBoxes=False) as font:
        family = transform(font, plus=plus)
        data = BytesIO()
        font.save(data)
    output.mkdir(parents=True, exist_ok=True)
    dest = output / (family.replace(" ", "") + "-" + source.name)
    with dest.open("xb") as stream:
        stream.write(data.getvalue())
    return dest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", nargs="+", type=Path, help="TTF files or folders")
    parser.add_argument("-o", "--output", type=Path, default=Path("patched"))
    parser.add_argument("--plus", action="store_true",
                        help="build the Plus family with seven extra symbol fallbacks")
    args = parser.parse_args()
    files = set()
    for item in args.inputs:
        if item.is_dir():
            for prefix in FAMILIES:
                files.update(item.glob(prefix + "NerdFontPropo-*.ttf"))
        else:
            files.add(item)
    if not files:
        parser.error("no matching Propo fonts in those folders")
    for source in sorted(files):
        try:
            print(patch(source, args.output, plus=args.plus))
        except (OSError, ValueError, TTLibError, KeyError) as exc:
            parser.exit(1, f"{source}: {exc}\n")


if __name__ == "__main__":
    main()
