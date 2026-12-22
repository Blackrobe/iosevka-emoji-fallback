# Iosevka emoji fallback

Does 🙃 look like a tiny text symbol between two colorful faces? A terminal can use the monochrome glyph in your coding font before it tries the system emoji font. This Python tool makes a separate copy of Iosevka that lets the renderer look elsewhere for 75 emoji.

| Original Nerd Fonts family | Select after installation |
| --- | --- |
| IosevkaTerm Nerd Font Propo | **Iosevka Term Emoji** |
| IosevkaTermSlab Nerd Font Propo | **Iosevka Term Slab Emoji** |

The copies keep the original letter shapes, spacing, ligatures and Nerd Font icons. No fonts or emoji artwork are bundled. Color, alignment and fallback depend on your app and operating system.

## Try it

1. Install Python 3.11 or newer. Download [Iosevka Term](https://github.com/ryanoasis/nerd-fonts/releases/download/v3.5.1/IosevkaTerm.zip), [Term Slab](https://github.com/ryanoasis/nerd-fonts/releases/download/v3.5.1/IosevkaTermSlab.zip), or both. Extract the desired **Propo** TTF files directly into a folder called `originals` beside `patch.py`. Start with Regular, Medium and Bold and their italics.
2. Open a terminal in the project folder. In a Python virtual environment, run

   ```sh
   python -m pip install -r requirements.txt
   python patch.py originals
   ```

   You can also pass individual files and choose an output folder with `-o`. Folder scans only match the standard Propo filenames in that folder. The patcher runs offline and refuses to overwrite files. If a batch stops, previous outputs remain. Use a fresh destination for a retry.
3. Install the copies in `patched/` using your operating system's font installer. On Windows, select the files, right-click and choose **Install**. Restart your terminal when convenient and select one of the new family names above.
4. Compare these characters in your terminal before and after switching. You can also open [compare.html](compare.html) locally with both families installed.

   > 😂 😉 🙃 😎 😐 😶 🙁 🙂 ✅ ❌ ⚡ ⭐ 🔔 🖤 🤍

To undo, switch back to the original family and uninstall the copies. If you see empty boxes, check that your terminal supports font fallback and has access to an emoji font.

## What changes

The fixed list in [patch.py](patch.py) covers 75 default emoji shared by both tested fonts and Segoe UI Emoji. The tool removes their Unicode mappings and changes the font names so the copies can coexist. It leaves the glyph outlines in place. This is a targeted workaround for single characters. Complex sequences, flags and terminal cell widths can still vary.

The reference inputs are static Nerd Fonts 3.5.1 Propo builds of Iosevka 34.8.0. To exercise the integration tests, set the `IOSEVKA_DIR` environment variable to a folder containing all six styles listed above for both families. Run `python -m unittest -v`. Without that variable the font integration test is skipped.

## Credits and licensing

Copyright © 2026 Blackrobe. The patcher, tests, comparison page and documentation are licensed under the [SIL Open Font License 1.1](LICENSE). This project declares no Reserved Font Names.

The upstream fonts, icons and dependencies retain their own licenses. The patcher preserves the embedded copyright and license notices in generated copies.

- [Iosevka](https://github.com/be5invis/Iosevka) by Renzhi Li (Belleve Invis), [SIL Open Font License 1.1](https://github.com/be5invis/Iosevka/blob/v34.8.0/LICENSE.md).
- [Nerd Fonts](https://github.com/ryanoasis/nerd-fonts) by Ryan L McIntyre and contributors. See the [project licenses](https://github.com/ryanoasis/nerd-fonts/blob/v3.5.1/LICENSE) and [individual icon licenses](https://github.com/ryanoasis/nerd-fonts/blob/v3.5.1/license-audit.md) before redistributing generated fonts.
- [FontTools](https://github.com/fonttools/fonttools) reads and writes the font tables.
