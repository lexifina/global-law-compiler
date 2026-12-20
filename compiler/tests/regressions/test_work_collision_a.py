"""A release must not merge unrelated first sightings with identical words."""
import pytest
import unittest
from importlib.util import find_spec


@unittest.skipUnless(find_spec("compiler.ids"), "requires identity core")
class WorkCollision(unittest.TestCase):
    @pytest.mark.xfail(reason="FLAG-10205 (main predates dda601b)", raises=pytest.fail.Exception, strict=False)
    def test_single_release_cross_work_reassignment(self):
        from compiler.ids import manifest
        from compiler.ids.canon import IdentityError, hashed_key
        from compiler.ids.crosswalk import Crosswalk
        from compiler.ids.lineage import Lineage
        from compiler.ids.registry import Registry
        from compiler.ids.resolver import occurrence, resolve
        from compiler.ids.tombstone import Tombstones

        reg = Registry()
        cw = Crosswalk(reg)
        words = hashed_key("pexpr", ["Repealed."])
        for i in range(2):
            w = reg.mint("work", "first_seen", 1)
            x = reg.mint("expression", "first_seen", 1)
            o = occurrence(hashed_key("node", [w, i]), "art:1", words)
            resolve(reg, cw, Lineage(), Tombstones(), 1, w, x, None, [o],
                    observed_at="2026-12-15T00:00:00Z")
        stores = dict.fromkeys(manifest.STORES, b"")
        stores.update(registry=reg.snapshot(), occurrences=cw.snapshot())
        manifest.check(manifest.build(1, stores), stores)
        a, b = cw.occurrences
        self.assertNotEqual(a["work"], b["work"])
        self.assertNotEqual(a["provision_key"], b["provision_key"])
        self.assertEqual(a["pexpr"], b["pexpr"])
        self.assertEqual([a["outcome"], b["outcome"]], ["new", "new"])
        old, new = (row["provision_key"].encode() for row in (b, a))
        self.assertEqual(stores["occurrences"].count(old), 1)
        stores["occurrences"] = stores["occurrences"].replace(old, new)
        with pytest.raises(IdentityError):
            manifest.build(1, stores)
