"""OBS-60226: optional live consumer test, without executing the dashboard.

Pass a copy of the consumer as the sole argument when running this file.
"""
import ast
import json
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest


def functional(stat):
    if not stat.get('sha_ok') or stat.get('unparsed'):
        return False
    if stat.get('stated_basis') == 'source' and stat.get('stated') is not None:
        return stat.get('provisions') == stat['stated']
    return True


def examples():
    for eligible, fields in [
        (True, {}),
        (True, dict(stated=7)),
        (True, dict(stated_basis='legacy', stated=7)),
        (True, dict(stated_basis='SOURCE', stated=7)),
        (True, dict(stated_basis='source', stated=None, stated_legacy=7)),
        (True, dict(stated_basis='source', stated=2, stated_legacy=7)),
        (False, dict(stated_basis='source', stated=0)),
        (True, dict(stated_basis='source', stated=0, provisions=0)),
        (False, dict(stated_basis='source', stated=7, stated_legacy=2)),
        (False, dict(sha_ok=False, stated=2)),
        (False, dict(unparsed=1, stated_basis='legacy', stated=2)),
    ]:
        row = dict(sha_ok=True, unparsed=0, nodes=5, provisions=2, references=1)
        row.update(fields)
        yield row, eligible


class TestSourceBasis(unittest.TestCase):
    def test_contract(self):
        for row, eligible in examples():
            self.assertEqual(functional(row), eligible, row)

    def check_consumer(self, path):
        module = ast.parse(Path(path).read_text())
        shard, = [fn for fn in module.body if isinstance(fn, ast.FunctionDef)
                  and fn.name == '_shard']
        ns = dict(os=os, json=json, _cache={}, _fresh={})
        exec(compile(ast.Module([shard], []), path, 'exec'), ns)
        with TemporaryDirectory(dir='.') as directory:
            for i, (row, eligible) in enumerate(examples()):
                sp = Path(directory) / str(i)
                sp.write_text(json.dumps(row) + '\n')
                result = [1, int(eligible), 5, row['provisions'], 1]
                self.assertEqual(ns['_shard'](str(sp)), result, row)
                st = sp.stat()
                ns['_cache'][str(sp)] = [f'{st.st_size}:{int(st.st_mtime)}', [0]*5]
                self.assertEqual(ns['_shard'](str(sp)), result, 'stale cache')
                ns['_cache'].update(ns['_fresh'])
                self.assertEqual(ns['_shard'](str(sp)), result, 'new cache')
        print('PASS: 11 cold, 11 old cache, 11 warm')


if __name__ == '__main__':
    if len(sys.argv) == 2:
        TestSourceBasis().check_consumer(sys.argv[1])
    else:
        unittest.main()
