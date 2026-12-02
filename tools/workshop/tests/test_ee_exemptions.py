"""gen_recipe must exempt only what the workshop declared, validated, and that has no ROM symbol."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import ee_exemptions as ex  # noqa: E402

MAPS = [{"id": "MAP_EE_AUBE", "folder": "EeAube", "rom": None},
        {"id": "MAP_ROUTE101", "folder": "Route101", "rom": 123}]
LAYOUTS = [{"id": "LAYOUT_EE_AUBE", "name": "EeAube_Layout", "rom": None},
           {"id": "LAYOUT_ROUTE101", "name": "Route101_Layout", "rom": 456}]


def applied(*files):
    return {"aube": {"map": "MAP_EE_AUBE", "layout": "LAYOUT_EE_AUBE", "files": list(files)}}


class Exemptions(unittest.TestCase):
    def build(self, *files):
        return ex.build(applied(*files), MAPS, LAYOUTS)

    def test_declared_workshop_folders_are_owned(self):
        owned, shared = self.build("data/maps/EeAube/", "data/layouts/EeAube/",
                                   "data/layouts/layouts.json", "data/maps/Route101/map.json")
        self.assertEqual(owned, {"data/maps/EeAube/", "data/layouts/EeAube/"})
        self.assertEqual(shared, {"data/layouts/layouts.json", "data/maps/Route101/map.json"})

    def test_broad_or_rom_folders_refused(self):
        for bad in ("data/", "data/maps/", "graphics/", "data/maps/Route101/", "data/layouts/Route101/",
                    "data/maps/Other/"):
            with self.assertRaises(ex.ExemptionError, msg=bad):
                self.build(bad)

    def test_path_tricks_refused(self):
        for bad in ("../x/", "/etc/", "data/../maps/EeAube/", "data//maps/EeAube/", "", "a\\b/"):
            with self.assertRaises(ex.ExemptionError, msg=bad):
                self.build(bad)

    def test_unlisted_files_exempt_nothing(self):
        owned, shared = self.build("graphics/pokemon/x.4bpp", "data/event_scripts.s")
        self.assertEqual((owned, shared), (set(), set()))
        self.assertFalse(ex.literal_allowed("graphics/pokemon/x.4bpp", 100, 100, owned, shared))

    def test_literal_rules(self):
        owned, shared = self.build("data/maps/EeAube/", "data/layouts/layouts.json")
        self.assertTrue(ex.literal_allowed("data/maps/EeAube/map.json", 500, 500, owned, shared))
        self.assertTrue(ex.literal_allowed("data/layouts/layouts.json", 40000, 800, owned, shared))
        self.assertFalse(ex.literal_allowed("data/layouts/layouts.json", 40000, 20000, owned, shared))
        self.assertFalse(ex.literal_allowed("data/maps/Route101/map.json", 3000, 10, owned, shared))
        self.assertTrue(ex.literal_allowed("data/maps/Route101/map.json", 3000, 0, owned, shared))

    def test_undeclared_map_cannot_own_a_folder(self):
        other = {"x": {"map": "MAP_EE_OTHER", "layout": "LAYOUT_EE_OTHER", "files": ["data/maps/EeAube/"]}}
        with self.assertRaises(ex.ExemptionError):
            ex.build(other, MAPS, LAYOUTS)


if __name__ == "__main__":
    unittest.main()
