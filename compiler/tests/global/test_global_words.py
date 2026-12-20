"""No invented word boundary; ordering is part of content identity."""
import unittest
from compiler.ids import keys, canon


class Words(unittest.TestCase):
    def test_empty_stream(self):
        for value in ('第十八条','المادة','มาตรา','סעיף','አንቀጽ','Άρθρο','статья','धारा','article','tikanga','Điều'):
            with self.subTest(value=value):
                data = value.encode()
                m = len(value[:1].encode())
                h, e = keys.text_key(data), keys.text_key(b'')
                d = {h:data, e:b''}
                pieces = [(h,0,m),(h,m,len(data))]
                self.assertEqual(value, keys.enacted_text(d,pieces))
                pieces.insert(1,(e,0,0))
                try:
                    result = keys.enacted_text(d,pieces)
                except canon.IdentityError:
                    continue
                self.assertEqual(value, result)

    def test_order(self):
        h = keys.text_key(b'not permitted')
        children = [('article',keys.subtree_key(keys.content_key(s),'article',[]))
                    for s in ('first','last')]
        for form in (set,frozenset):
            with self.subTest(form=form, kind='text'), self.assertRaises(canon.IdentityError):
                keys.enacted_text({h:b'not permitted'},form([(h,0,3),(h,4,13)]))
            with self.subTest(form=form, kind='tree'), self.assertRaises(canon.IdentityError):
                keys.subtree_key(keys.content_key(''),'part',form(children))


if __name__ == '__main__':
    unittest.main()
