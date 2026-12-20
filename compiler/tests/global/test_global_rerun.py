"""B1 repeatability over multilingual script and calendar witnesses."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import unittest


LABELS = ('§ 2 bis', 'المادة ٢ ١٤٤٥ هـ', 'ماده ۲ ۱۴۰۲', 'धारा २', '第二条 令和五年',
          'มาตรา ๒ พ.ศ. ๒๕๖๖', 'ст. 2', 'άρθρο δεύτερο', 'סעיף ב תשפ״ד',
          'አንቀጽ ፪ ፳፻፲፮', '第２條', 'Article 2 quater')


def rows():
    from compiler.ids import keys, canon
    out = []
    for i, label in enumerate(LABELS):
        for j, gap in enumerate((' ', '\u00a0', '\u200f ', '  ')):
            raw = ('\ufeff' + label + gap + 'x\n').encode()
            h = hashlib.sha256(raw).hexdigest()
            text = keys.enacted_text({h: raw}, [(h, 3, len(raw) - 1)])
            if keys.text_key(raw) != h or keys.source_key(raw) != h:
                raise ValueError('source digest changed')
            tree = canon.hashed_key('tree', ['repeat', str(i)])
            out.append([keys.node_key(tree, [1, j+1]), keys.text_key(raw),
                        keys.pexpr_key(text), keys.content_key(text)])
    return out


class Replay(unittest.TestCase):
    def test_repeat(self):
        expected = rows()
        for col in (0, 1):
            self.assertEqual(len({r[col] for r in expected}), 48)
        for seed in ('17', '350'):
            result = subprocess.check_output(
                [sys.executable, '-B', str(Path(__file__).resolve())], timeout=20,
                env=dict(os.environ, PYTHONHASHSEED=seed, PYTHONPATH=os.pathsep.join(sys.path)))
            self.assertEqual(json.loads(result), expected)


if __name__ == '__main__':
    print(json.dumps(rows()))
