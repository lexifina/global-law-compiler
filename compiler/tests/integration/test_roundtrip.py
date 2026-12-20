"""Integration sentinel. Run with both cores on the import path."""
import unittest

if __package__:
    from .whole import Snapshot, expression, provision_shape
else:
    from whole import Snapshot, expression, provision_shape

try:
    from compiler.ids.canon import IdentityError, hashed_key
    from compiler.ids.crosswalk import alias, Crosswalk
    from compiler.ids.keys import acquisition_key, enacted_text, pexpr_key, rendition_key, text_key
    from compiler.ids.lineage import Lineage
    from compiler.ids.registry import Registry, from_blob
    from compiler.ids.resolver import occurrence, resolve
    from compiler.ids.tombstone import Tombstones
    from compiler.store import count_rows
except ModuleNotFoundError as exc:
    if exc.name not in ('compiler', 'compiler.ids', 'compiler.store'):
        raise
    HAVE_CORES = False
else:
    HAVE_CORES = True


@unittest.skipUnless(HAVE_CORES, 'requires identity and store')
class RoundTrip(unittest.TestCase):
    def test_retrieve_same_text_not_same_rights(self):
        h = text_key(b'Same bytes')
        a, b = [acquisition_key(h, holding, 'same.file', 'commit', '0'*40)
                for holding in ('gazette', 'repository')]
        self.assertNotEqual(a, b)

    def test_public_pair_after_new_rendition_and_reload(self):
        reg = Registry()
        work, edition = [reg.mint(k, 'first_seen', 'g1') for k in ('work', 'expression')]
        cross = Crosswalk(reg)
        stable = None
        for i, (fmt, body, cuts) in enumerate([
                ('plain_text', '1. Á\u00a0B', [(3, 5), (5, 8)]),
                ('web_page', '§ 1 Á[note]B', [(5, 7), (13, 14)]),
                ('web_page', '§ 1 Á[note]B', [(5, 7), (7, 7), (13, 14)])], 1):
            data = body.encode()
            h = text_key(data)
            rend = rendition_key(edition, fmt, [(h, 'sample@1')])
            text = enacted_text({h: data}, [(h, a, b) for a, b in cuts])
            n = hashed_key('node', ['g', i])
            rows = resolve(reg, cross, Lineage(), Tombstones(), f'g{i}', work, edition,
                           rend, [occurrence(n, 'art:1', pexpr_key(text))])
            [row] = [r for r in rows if r['new_occurrence']]
            p, e = row['provision_key'], row['pexpr']
            self.assertTrue(provision_shape(p))
            self.assertEqual(e, expression('Á B'))
            if stable is None:
                stable = (p, e)
                cross.add_alias(alias('publisher', 'print', 'A1', p,
                                      {'text': h, 'start': 0, 'end': 1}))
            self.assertEqual((p, e), stable)
            self.assertEqual(count_rows(cross.snapshot()), i)
            reg = from_blob(reg.snapshot())
            cross = Crosswalk.from_blobs(reg, cross.alias_snapshot(), cross.snapshot())
            self.assertEqual(cross.lookup('print', 'A1')['targets'], [p])
            seen = cross.sightings(work, edition, rend)[p]
            self.assertEqual(seen['occurrence'], n)
            view = Snapshot([(p, seen['pexpr'], text, work, seen['address'])], [], [])
            self.assertFalse(view.errors)
            self.assertEqual(view.cite(*stable), 'Á B')
            self.assertRaises(KeyError, view.cite, n, e)
            self.assertRaises(IdentityError, alias, 'publisher', 'print', 'A1', n,
                              {'text': h, 'start': 0, 'end': 1})
