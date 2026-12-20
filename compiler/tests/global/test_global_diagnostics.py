"""Opt-in test of reviewed external snapshot scripts. No real data paths."""
import hashlib
import io
import json
import os
from pathlib import Path, PurePosixPath
import stat
from types import SimpleNamespace as NS
import unittest


@unittest.skipUnless(os.getenv('GLC_DIAGNOSTICS'), 'reviewed diagnostic scripts required')
class Diagnostics(unittest.TestCase):
    def replay(self, script, blocked=None):
        from compiler.ids import keys, spans
        import intake_paths
        src = (Path(os.environ['GLC_DIAGNOSTICS']) / (script+'.py')).read_text()
        self.assertEqual(hashlib.sha256(src.encode()).hexdigest(), PINS[script])
        names = ['coe-ecthr', '.hidden', 'sealed', 'link', 'error', 'ok']
        root = PurePosixPath('/virtual')
        court = root / 'jud/corpora'
        intl = root / 'intl/index'
        national = root / 'index'
        events = []
        files = {
            root/'work/universe/per_country.csv': 'cc,level\n'+''.join(n+',2\n' for n in names+['../bad']),
            root/'fresh-coverage.json': json.dumps([dict(id=n, kind='court', n=0) for n in names+['../bad']]),
            court/'ok/decisions.csv': ('decision_id,text_file,file\n'
                                       'bad,../escape.txt,/abs.txt\n'
                                       'bad,text/secret.txt,.hidden/data.txt\n'
                                       'item,ok.txt,\n'),
            court/'ok/item.txt': '§1', court/'ok/ok.txt': '§2',
            national/'ok/META.json': '{}', intl/'ok/META.json': '{}',
        }
        class Virtual(PurePosixPath):
            @classmethod
            def cwd(cls):
                return cls(root)

            def lstat(self):
                events.append(self)
                if self.name == 'SEALED.md':
                    if self.parent.name == 'error':
                        raise PermissionError
                    if self.parent.name not in ('sealed', 'text') and self.parent != blocked:
                        raise FileNotFoundError
                    mode = stat.S_IFLNK
                elif self.name in ('link', 'bad.txt', 'bad.pdf'):
                    mode = stat.S_IFLNK
                elif self in files or self.name == 'provisions.parquet':
                    mode = stat.S_IFREG
                elif self.suffix:
                    raise FileNotFoundError
                else:
                    mode = stat.S_IFDIR
                return NS(st_mode=mode)

            def iterdir(self):
                events.append(('list', self))
                return (self/n for n in names)

            def stat(self):
                if self not in files:
                    raise AssertionError(self)
                return NS(st_size=4)

            def read_text(self):
                return reader(self).read()

            def read_bytes(self):
                return self.read_text().encode()

        def reader(p, mode='r', **kw):
            events.append(('open', p))
            if mode == 'x':
                self.assertIn(p, [root/'fresh-coverage.json', root/'fresh-extra.json'])
                return io.StringIO()
            return io.StringIO(files[p])

        def parquet(p):
            events.append(('parquet', p))
            self.assertIn(p, [intl/'ok/provisions.parquet', national/'ok/provisions.parquet'])
            return NS(metadata=NS(num_rows=0))

        imports = {'pathlib': NS(Path=Virtual), 'intake_paths': intake_paths,
                   'compiler.ids': NS(keys=keys, spans=spans),
                   'pyarrow.parquet': NS(parquet=NS(ParquetFile=parquet)),
                   'lxml': NS(etree=None), 'subprocess': NS()}

        def resolve(name, *args):
            if name in imports:
                return imports[name]
            self.assertIn(name, ['unicodedata', 'csv', 'collections', 'itertools', 'hashlib', 're', 'json'])
            return __import__(name)

        env = {'__builtins__': dict(vars(__import__('builtins')), __import__=resolve,
                                   open=reader, print=lambda *args: None)}
        exec(compile(src.replace('/data/lint', '/virtual'), script, 'exec'), env)
        for p in events:
            if isinstance(p, tuple):
                p = p[1]
            self.assertFalse(set(p.parts) & {'coe-ecthr', '.hidden', '..', 'escape.txt', 'abs.txt'})
            self.assertFalse(set(p.parent.parts) & {'link'})
            if set(p.parent.parts) & {'sealed', 'text', 'error'} or blocked in p.parents:
                self.assertEqual(p.name, 'SEALED.md')
                self.assertNotIn(('list', p.parent), events)
        self.assertEqual(('open', court/'ok/decisions.csv') in events, blocked != court)
        if script == 'coverage':
            for parent in (intl, national):
                self.assertEqual(('parquet', parent/'ok/provisions.parquet') in events, blocked != parent)
            self.assertEqual(env['counts']['checked'], int(blocked != court))
        else:
            self.assertEqual(env['c']['.txt'], int(blocked != court))

    def test_coverage(self):
        for path in [None, 'intl/index', 'index', 'jud/corpora']:
            with self.subTest(parent=path):
                self.replay('coverage', PurePosixPath('/virtual', path) if path else None)

    def test_more(self):
        for path in [None, PurePosixPath('/virtual/jud/corpora')]:
            with self.subTest(parent=path):
                self.replay('more', path)


PINS = {'coverage': '5d6d2011ada323ab5d2dcc3b7a360ad6a8af5475fddbef102d47b754f483d587', 'more': '70d8b79e0aa422e7891e6110ad0d0d21ace4eb53a0141332acd83ab8c2d577ca'}
