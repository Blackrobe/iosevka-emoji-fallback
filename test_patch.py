# Copyright (c) 2026, Blackrobe
# SPDX-License-Identifier: OFL-1.1-no-RFN
"""Run against local originals with IOSEVKA_DIR pointing at their folder."""
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from fontTools.ttLib import TTFont
from patch import FAMILIES, REMOVE, patch


class PatchTests(unittest.TestCase):
    def test_selection(self):
        self.assertEqual(len(REMOVE), 82)
        self.assertIn(ord("🙃"), REMOVE)
        self.assertFalse(REMOVE.intersection(range(0xE000, 0xF900)))

    def test_default_families_and_symbols(self):
        self.assertEqual(FAMILIES, {
            "IosevkaTerm": "Iosevka Term Emoji",
            "IosevkaTermSlab": "Iosevka Term Slab Emoji",
        })
        self.assertTrue(set(map(ord, "⚠❤☀⚙⏱☑❄")).issubset(REMOVE))
        self.assertFalse(REMOVE.intersection(range(128)))
        self.assertFalse(REMOVE.intersection(map(ord, "←↑→↓↔↕©®™∞≠")))

    @unittest.skipUnless(os.getenv("IOSEVKA_DIR"), "provide local originals")
    def test_roundtrip(self):
        root = Path(os.environ["IOSEVKA_DIR"])
        with TemporaryDirectory() as tmp:
            out = Path(tmp)
            for prefix, family in FAMILIES.items():
                for style in ("Regular", "Italic", "Medium", "MediumItalic", "Bold", "BoldItalic"):
                    src = root / f"{prefix}NerdFontPropo-{style}.ttf"
                    with self.subTest(font=src.name):
                        dest = patch(src, out)
                        with TTFont(src) as old, TTFont(dest) as new:
                            self.assertEqual(new["name"].getBestFamilyName(), family)
                            self.assertEqual(old.keys(), new.keys())
                            for char in "⚠❤☀☁✈⚙🛠⏱☑❄":
                                self.assertNotIn(ord(char), new.getBestCmap())
                            for char in "#*0123456789":
                                self.assertEqual(new.getBestCmap()[ord(char)],
                                                 old.getBestCmap()[ord(char)])
                            for field in (0, 13, 14):
                                self.assertEqual(old["name"].getDebugName(field),
                                                 new["name"].getDebugName(field))
                            for tag in old.reader.keys():
                                if tag not in {"name", "cmap", "head"}:
                                    self.assertEqual(old.reader[tag], new.reader[tag], tag)
                            for table in old["cmap"].tables:
                                mapped = new["cmap"].getcmap(table.platformID, table.platEncID)
                                if table.format == 14:
                                    self.assertEqual(mapped.uvsDict, table.uvsDict)
                                else:
                                    expected = {k: v for k, v in table.cmap.items() if k not in REMOVE}
                                    self.assertEqual(mapped.cmap, expected)
                        if style == "Regular":
                            with self.assertRaises(FileExistsError):
                                patch(src, out)
                            with self.assertRaises(ValueError):
                                patch(dest, out)


if __name__ == "__main__":
    unittest.main()
