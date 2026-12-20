"""Synthetic source anchors for verifier spot readings."""
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from draw import choose, guard, anchor, sha


class DrawTests(unittest.TestCase):
    def test_sampling(self):
        keys = [('tree', str(i)) for i in range(90)]
        a = choose(keys, 123)
        self.assertEqual(len(set(a)), 30)
        self.assertEqual(a, choose(reversed(keys), 123))
        self.assertNotEqual(a, choose(keys, 124))
        for bad in (keys[:29], keys + keys[:1], [('tree', '')] + keys):
            with self.assertRaises(ValueError):
                choose(bad, 123)

    def test_scope(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            p = root / 'a' / 'b'
            p.parent.mkdir()
            p.write_bytes(b'held')
            self.assertEqual(guard(root, p), p)
            (root / 'link').symlink_to(p.parent)
            for bad in (root / 'link/b', root / 'a/../a/b', root / 'jud/corpora/coe-ecthr/x', root.parent):
                with self.assertRaises(ValueError):
                    guard(root, bad)
            (p.parent / 'SEALED.md').touch()
            with self.assertRaises(ValueError):
                guard(root, p)

    def setUp(self):
        b = '## § 1. Law\nLine two\n§ 1.'.encode()
        self.args = dict(held=b, held_path='unit/a', original=b,
                         aq={'path': 'a', 'source_sha256': sha(b), 'acquisition_id': 'A'},
                         txt={'text_sha256': sha(b), 'source_sha256': sha(b),
                              'acquisition': 'A', 'method': 'as_received'},
                         registered=b, independent=b, start=0, end=len(b),
                         heading='§ 1.', file='a')

    def test_digest_and_line(self):
        e = anchor(**self.args)
        self.assertEqual(e['last_line'], 3)
        self.assertEqual(e['lead'], sha('## § 1. Law'.encode()))
        self.assertEqual(e['span'], sha(self.args['held']))
        self.assertEqual(e['first_line'], 1)
        self.assertEqual(anchor(**dict(self.args, heading=None, start=13))['first_line'], 2)

    def test_wrong_bindings(self):
        for wrong in (dict(start=-1), dict(start=4), dict(end=4), dict(end=550),
                      dict(start=False), dict(start=13, heading='§ 1.'), dict(heading='§ 2.'),
                      dict(held=b''), dict(original=b''), dict(independent=b''),
                      dict(registered=b''), dict(file='ba'), dict(held_path='unit/not-a'),
                      dict(aq=dict(self.args['aq'], acquisition_id='B')),
                      dict(txt=dict(self.args['txt'], source_sha256='wrong'))):
            with self.subTest(fields=list(wrong)), self.assertRaises(ValueError):
                anchor(**dict(self.args, **wrong))

    def test_marked_up(self):
        raw = b'<s>Title</s>'
        text = b'Title\n'
        args = dict(held=raw, original=raw, registered=text, independent=text,
                    aq=dict(self.args['aq'], source_sha256=sha(raw)),
                    txt=dict(self.args['txt'], source_sha256=sha(raw),
                             text_sha256=sha(text), method='markup_stripped'),
                    end=len(text), heading='Title')
        self.assertEqual(anchor(**dict(self.args, **args))['lead'], sha(b'Title'))
        with self.assertRaises(ValueError):
            anchor(**dict(self.args, **dict(args, independent=raw)))
