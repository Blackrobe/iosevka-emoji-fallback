# Copyright (c) 2026, Blackrobe
# SPDX-License-Identifier: OFL-1.1-no-RFN
"""Run against local originals with IOSEVKA_DIR pointing at their folder."""
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from fontTools.ttLib import TTFont
from patch import FAMILIES, PLUS_FAMILIES, PLUS_REMOVE, REMOVE, patch


class PatchTests(unittest.TestCase):
    def test_selection(self):
        self.assertEqual(len(REMOVE), 75)
        self.assertIn(ord("🙃"), REMOVE)
        self.assertFalse(REMOVE.intersection(range(0xE000, 0xF900)))

    def test_plus_selection(self):
        self.assertEqual(PLUS_REMOVE - REMOVE, set(map(ord, "⚠❤☀⚙⏱☑❄")))
        self.assertEqual(len(PLUS_REMOVE), 82)
        self.assertFalse(PLUS_REMOVE.intersection(range(128)))
        self.assertFalse(PLUS_REMOVE.intersection(map(ord, "←↑→↓↔↕©®™∞≠")))

    @unittest.skipUnless(os.getenv("IOSEVKA_DIR"), "provide local originals")
    def test_roundtrip(self):
        for plus in (False, True):
            with self.subTest(plus=plus):
                self.check_fonts(plus)

    def check_fonts(self, plus):
        families = PLUS_FAMILIES if plus else FAMILIES
        remove = PLUS_REMOVE if plus else REMOVE
        root = Path(os.environ["IOSEVKA_DIR"])
        with TemporaryDirectory() as tmp:
            out = Path(tmp)
            for prefix, family in families.items():
                for style in ("Regular", "Italic", "Medium", "MediumItalic", "Bold", "BoldItalic"):
                    src = root / f"{prefix}NerdFontPropo-{style}.ttf"
                    with self.subTest(font=src.name):
                        dest = patch(src, out, plus=plus)
                        with TTFont(src) as old, TTFont(dest) as new:
                            self.assertEqual(new["name"].getBestFamilyName(), family)
                            self.assertEqual(old.keys(), new.keys())
                            if plus:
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
                                    expected = {k: v for k, v in table.cmap.items() if k not in remove}
                                    self.assertEqual(mapped.cmap, expected)
                        if style == "Regular":
                            with self.assertRaises(FileExistsError):
                                patch(src, out, plus=plus)
                            with self.assertRaises(ValueError):
                                patch(dest, out, plus=plus)


if __name__ == "__main__":
    unittest.main()
