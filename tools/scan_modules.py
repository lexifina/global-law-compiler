#!/usr/bin/env python3
"""Run the standalone detection modules in pipeline/checks/modules over the text files of a law repository.

    python3 -I tools/scan_modules.py --lang ca andorra-law/lleis/2018-031 > flags.jsonl

Prints one JSON line per flag: file, module, check, name, start, end (code points in the file text, end
exclusive), score (0-100), words (the flagged span) and reason. A flag is a candidate for a reader, never
a confirmed error. Standard library only. See docs/reproduce/lint.md.

Only `text` and `logic` run from this repository alone: `refs` and `cross` also need their sibling data
files (refs_keys.json.gz, cross_pt.json.gz), which are not part of it.
"""
import argparse
import importlib
import json
import os
import re
import sys
from pathlib import Path

MODULES = Path(__file__).resolve().parents[1] / 'pipeline' / 'checks' / 'modules'
STANDALONE = ('text', 'logic')
SUFFIXES = ('.md', '.txt')


def load(names, folder=MODULES):
    sys.path.insert(0, str(folder))
    try:
        return [importlib.import_module(n) for n in names]
    finally:
        sys.path.pop(0)


def enabled(mod, lang, text):
    """Checks of one module that apply to the language and whose cheap gate matches the text."""
    out = set()
    for k, c in mod.CHECKS.items():
        if c['langs'] != '*' and lang not in c['langs']:
            continue
        try:
            if not re.search(c['gate'], text):
                continue
        except re.error:
            pass  # a gate this regex engine cannot read: let the check itself decide
        out.add(k)
    return out


def scan_text(mods, text, lang, *, path='text', level='acts', cc='xx', title=''):
    for mod in mods:
        on = enabled(mod, lang, text)
        if not on:
            continue
        for k, a, b, score, why in mod.scan(text, lang, level, path, path, cc=cc, title=title, enabled=on):
            yield dict(file=path, module=mod.__name__, check=k, name=mod.CHECKS[k]['name'], start=a, end=b,
                       score=score, words=text[a:b], reason=why)


def files(paths):
    for p in map(Path, paths):
        if p.is_file():
            yield p
            continue
        for base, dirs, names in os.walk(p):
            dirs[:] = sorted(d for d in dirs if not d.startswith('.'))
            for n in sorted(names):
                if n.endswith(SUFFIXES):
                    yield Path(base) / n


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('--lang', required=True, help='two-letter language code of the texts')
    ap.add_argument('--cc', default='xx', help='country code passed to the checks')
    ap.add_argument('--modules', default=','.join(STANDALONE))
    ap.add_argument('paths', nargs='+')
    a = ap.parse_args(argv)
    mods = load(a.modules.split(','))
    n = flags = 0
    for f in files(a.paths):
        n += 1
        text = f.read_text(encoding='utf-8', errors='replace')
        for row in scan_text(mods, text, a.lang, path=f.as_posix(), cc=a.cc):
            flags += 1
            print(json.dumps(row, ensure_ascii=False))
    print(f'{n} files, {flags} flags', file=sys.stderr)


if __name__ == '__main__':
    main()
