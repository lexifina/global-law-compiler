"""Replay tool for EXP-30229 B / EXP-30230 B: relative-reference phrases per unit.

Usage: python3 relcount.py CC BLOBDIR [BLOBDIR ...] [--seed 30229] [--n 3000]
A unit is one text blob of a built tree generation. The sample is the n blobs with the
smallest SHA256(seed NUL blob name), so it is the same on any machine and file order.
Prints one JSON line: units, units with a relative phrase, phrases, and per-pattern counts.
The phrase lists follow de Maat, Winkels and van Engers (JURIX 2006) and Tran et al.
(AI and Law 22(1), 2014): anaphoric and positional references resolved against the
citing position. Read only: it opens the blobs and writes nothing.
"""
import argparse
import collections
import hashlib
import json
import os
import re

PHRASES = {
    'ee': {
        'nimetatud': r'\bnimetatud\b',
        'sama': r'\bsama\s+(?:paragrahvi|lõike|punkti|seaduse)',
        'käesolev': r'\bkäesoleva(?:s)?\s+(?:paragrahvi|lõike|seaduse|punkti|peatüki)',
        'eelmine': r'\b(?:eelmis|eelneva)\w*\s+(?:lõike|paragrahvi|punkti)',
        'järgmine': r'\bjärgmis\w*\s+(?:lõike|paragrahvi|punkti)',
    },
    'jp': {k: re.escape(k) for k in
           ('前項', '同条', '前条', '同項', '次条', '次項', '前号', '本条', '前各項', '同法', '同号')},
    'uk': {
        'this X': r'\bthis\s+(?:section|subsection|Part|Act|Schedule|paragraph|article|regulation|Chapter)\b',
        'X above': r'\b(?:section|subsection|paragraph|sub-paragraph)\s+\(?\w+\)?(?:\([a-z0-9]+\))*\s+above\b',
        'X below': r'\b(?:section|subsection|paragraph|sub-paragraph)\s+\(?\w+\)?(?:\([a-z0-9]+\))*\s+below\b',
        'that/the said X': r'\b(?:that|the\s+said)\s+(?:section|subsection|paragraph|Act|Part|Schedule)\b',
        'preceding/following': r'\bthe\s+(?:preceding|following)\s+(?:section|subsection|provisions|paragraph)',
    },
    'pl': {
        'niniejszy': r'\bniniejsz(?:ej|ego|ym)\s+(?:ustaw|artyku|rozporz|paragraf|rozdzia)',
        'poprzedni': r'\bpoprzedni\w*\s+(?:ust|art|pkt)',
        'następny': r'\bnastępn\w*\s+(?:artyku|ust|pkt)',
        'powyższy': r'\bpowyższ\w*',
    },
}
# Polish bare "w ust. N" (a paragraph of the same article), counted apart, against
# explicit "art. N ust. M".
PL_BARE = re.compile(r'(?<!art\. )(?<!\d )\bw\s+ust\.\s*\d+(?!\s*art)')
PL_EXPLICIT = re.compile(r'\bart\.\s*\d+\w*\s+ust\.\s*\d+')


def sample(dirs, seed, n):
    names = [(d, f) for d in dirs for f in os.listdir(d)]
    key = lambda df: hashlib.sha256(f'{seed}\0{df[1]}'.encode()).digest()
    return sorted(names, key=key)[:n]


def count(cc, units):
    rx = {k: re.compile(p) for k, p in PHRASES[cc].items()}
    per, hit_units, total = collections.Counter(), 0, 0
    extra = collections.Counter()
    for d, f in units:
        text = open(os.path.join(d, f), 'rb').read().decode('utf-8', 'replace')
        found = 0
        for k, r in rx.items():
            c = len(r.findall(text))
            per[k] += c
            found += c
        if cc == 'pl':
            b = len(PL_BARE.findall(text))
            extra['bare_ust_phrases'] += b
            extra['bare_ust_units'] += bool(b)
            extra['explicit_art_ust'] += len(PL_EXPLICIT.findall(text))
        hit_units += bool(found)
        total += found
    return dict(cc=cc, units=len(units), units_with_relative=hit_units,
                share=round(hit_units / max(1, len(units)), 4), phrases=total,
                per_pattern=dict(per), **dict(extra))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('cc', choices=sorted(PHRASES))
    ap.add_argument('dirs', nargs='+')
    ap.add_argument('--seed', type=int, default=30229)
    ap.add_argument('--n', type=int, default=3000)
    a = ap.parse_args()
    print(json.dumps(count(a.cc, sample(a.dirs, a.seed, a.n)), ensure_ascii=False))


if __name__ == '__main__':
    main()
