"""Operational invariant: changing a final point changes the cited expression."""
import unittest
from tlg_expected import known


class NestedPoint(unittest.TestCase):
    @known("FLAG-70161")
    def test_jp_point(self):
        from compiler.frontends.jp_git import ids_bind as api
        from compiler.ids.keys import enacted_text, pexpr_key
        from hashlib import sha256

        def expression(tail):
            head, intro = '第一条\n'.encode(), '次のとおり。\n'.encode()
            data = head + intro + tail.encode()
            h = sha256(data).hexdigest()
            cut = len(head) + len(intro)
            article = {'segments': [[h, 0, len(head), 'lead_in']]}
            paragraph = {'segments': [[h, len(head), cut, 'lead_in']]}
            point = {'segments': [[h, cut, len(data), None]]}
            child = api._extent(paragraph, [point])
            self.assertEqual(child[2], len(data))
            extent = api._extent(article, [paragraph])
            spans = api._enacted_spans(data, h, extent, '第一条', api.Bound())
            return pexpr_key(enacted_text({h: data}, spans))

        self.assertNotEqual(expression('一　甲'), expression('一　乙'))
