"""The first line of an unnumbered principal provision can be dispositive."""
import hashlib
import unittest
from importlib.util import find_spec


@unittest.skipUnless(find_spec('compiler.frontends.jp_git') and find_spec('compiler.ids'),
                     'requires the Japanese binding adapter and identity core')
class FirstLine(unittest.TestCase):
    def bound(self, text, label=None):
        from compiler.frontends.jp_git import ids_bind as J
        from compiler.ids import keys as K
        data = text.encode()
        th = hashlib.sha256(data).hexdigest()
        spans = J._enacted_spans(data, th, [th, 0, len(data), None], label, J.Bound())
        return K.pexpr_key(K.enacted_text({th: data}, spans))

    def test_single(self):
        from compiler.ids import keys as K
        text = '自動車道標識の様式は、別表の通りとする。'
        self.assertEqual(self.bound(text), K.pexpr_key(text))

    def test_first_line_change(self):
        tail = '\nこれを公布する。'
        self.assertNotEqual(self.bound('甲とする。' + tail), self.bound('乙とする。' + tail))

    def test_label_control(self):
        from compiler.ids import keys as K
        self.assertEqual(self.bound('第一条 甲とする。', '第一条'), K.pexpr_key('甲とする。'))
