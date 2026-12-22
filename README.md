# Iosevka emoji fallback

Does 🙃 look like a tiny text symbol between two colorful faces? A terminal can use the monochrome glyph in your coding font before it tries the system emoji font. This Python tool makes a separate copy of Iosevka that lets the renderer look elsewhere for 75 emoji, or 82 with the optional Plus families.

| Before | After |
| --- | --- |
| ![Tiny monochrome upside-down face and symbols in herdr Desktop](docs/before.png) | ![The same lines with full-color emoji in herdr Desktop](docs/after.png) |

[Windows](#windows) · [macOS](#macos) · [Linux](#linux) · [Check the result](#check-the-result)

| Original Nerd Fonts family | Default | With `--plus` |
| --- | --- | --- |
| IosevkaTerm Nerd Font Propo | **Iosevka Term Emoji** | **Iosevka Term Emoji Plus** |
| IosevkaTermSlab Nerd Font Propo | **Iosevka Term Slab Emoji** | **Iosevka Slab Emoji Plus** |

The copies keep the original letter shapes, spacing, ligatures and Nerd Font icons. The downloads contain the patcher and example screenshots. You supply the fonts. Color, alignment and fallback depend on your app and operating system.

## Make your copies

Download this project as a [ZIP](https://github.com/Blackrobe/iosevka-emoji-fallback/archive/refs/heads/main.zip) and extract it. Install Python 3.11 or newer.

1. Download [Iosevka Term](https://github.com/ryanoasis/nerd-fonts/releases/download/v3.5.1/IosevkaTerm.zip), [Term Slab](https://github.com/ryanoasis/nerd-fonts/releases/download/v3.5.1/IosevkaTermSlab.zip), or both.
2. Create an `originals` folder next to `patch.py`. Extract your **Propo** TTF files directly into it. Start with Regular, Medium, Bold and their italic styles. Example filenames include `IosevkaTermNerdFontPropo-Regular.ttf` and `IosevkaTermSlabNerdFontPropo-Medium.ttf`.
3. Open a terminal in the project folder. Follow the section for your operating system.

**For Plus**, add `--plus` after `originals` in the patch command below. Start from the original Propo fonts even if you already have the default copies installed. The Plus families can coexist with those copies.

Plus also lets your system render ⚠️ ❤️ ☀️ ⚙️ ⏱️ ☑️ ❄️. Removing the base mappings affects plain text too, even without the emoji selector. Keep the default version if you prefer Iosevka’s own text glyphs for these seven symbols. Both versions preserve digits, ASCII punctuation, arrows and private-use icons.

### Windows

In PowerShell, run

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe patch.py originals
```

In File Explorer, open `patched`, select the generated TTF files, right-click and choose **Install**. Leave the originals in place.

### macOS

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python patch.py originals
```

Open Font Book and drag the TTF files from `patched/` into the window. Confirm installation for your account.

### Linux

Install Python's venv support and Fontconfig if your distribution packages them separately. Run these commands to install for your user only.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python patch.py originals
font_dir="${XDG_DATA_HOME:-$HOME/.local/share}/fonts/iosevka-emoji-fallback"
mkdir -p "$font_dir"
cp -n patched/*.ttf "$font_dir/"
fc-cache -f "$font_dir"
```

## Check the result

Restart your terminal when convenient. Select your new family from the table above and compare these lines with the original family.

> 😂 😉 🙃 😎 😐 😶 🙁 🙂 ✅ ❌ ⚡ ⭐ 🔔 🖤 🤍
>
> ⚠️ ❤️ ☀️ ☁️ ✈️ ⚙️ 🛠️ ⏱️ ☑️ ❄️

Open [compare.html](compare.html) locally for a browser comparison. Browsers and terminals may choose different fallback fonts. If you see empty boxes, check that your terminal supports font fallback and has access to an emoji font.

**To undo**, select the original family again. Remove only the generated families in Windows Fonts settings or Font Book. On Linux, remove the copies you installed in the directory above and refresh the font cache.

**To retry**, use a fresh output directory with `-o`. The patcher works offline after setup and refuses to overwrite files. If a batch stops, previous outputs remain. You can pass individual TTF files or folders. Folder scans only match the standard Propo filenames directly in that folder.

## What changes

The fixed list in [patch.py](patch.py) covers 75 default emoji shared by both tested fonts and Segoe UI Emoji. The tool removes their Unicode mappings and changes the font names so the copies can coexist. It leaves the glyph outlines in place. This is a targeted workaround for single characters. Complex sequences, flags and terminal cell widths can still vary.

The reference inputs are static Nerd Fonts 3.5.1 Propo builds of Iosevka 34.8.0. To exercise the integration tests, set the `IOSEVKA_DIR` environment variable to a folder containing all six styles listed above for both families. Run `python -m unittest -v`. Without that variable the font integration test is skipped.

## Credits and licensing

Copyright © 2026 Blackrobe. The patcher, tests, comparison page and documentation are licensed under the [SIL Open Font License 1.1](LICENSE). This project declares no Reserved Font Names.

The upstream fonts, icons and dependencies retain their own licenses. The patcher preserves the embedded copyright and license notices in generated copies.

- [Iosevka](https://github.com/be5invis/Iosevka) by Renzhi Li (Belleve Invis), [SIL Open Font License 1.1](https://github.com/be5invis/Iosevka/blob/v34.8.0/LICENSE.md).
- [Nerd Fonts](https://github.com/ryanoasis/nerd-fonts) by Ryan L McIntyre and contributors. See the [project licenses](https://github.com/ryanoasis/nerd-fonts/blob/v3.5.1/LICENSE) and [individual icon licenses](https://github.com/ryanoasis/nerd-fonts/blob/v3.5.1/license-audit.md) before redistributing generated fonts.
- [FontTools](https://github.com/fonttools/fonttools) reads and writes the font tables.
