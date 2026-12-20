"""Combine pinned rule 6 scans without changing them or the generation.

Run common.absorb_census scan --family landact separately, with one owners
mode per report. Then, in the same detector/census environment:

    python -m compiler.frontends.landact.census GEN REPORT COMMIT \
        --owners extent --shards N --trees EMITTED --out TABLES

N and EMITTED are the runner's independent counts, not the eligible list
(which precedes the claim filter). Preserve unit breakdown even within a
jurisdiction. International collections without a country attribution stay
separate, never pooled as a single unknown country. Leads need review.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re

from ..common import absorb_census as ac


_GROUP = {
    'EU': {'eu-legislation', 'eu-delegated-acts', 'eu-implementing-acts',
           'eu-external-agreements', 'cjeu-judgments', 'cjeu-judgments-cellar',
           'ecb-legal-acts', 'emi-legal-acts'},
    'UN': {'un-treaties', 'unga', 'unsc'},
    'BR': {'brazil-treaty-series'},
    'IT': {'italy-treaty-series'},
    'JP': {'japan-treaty-series'},
}


def country(unit: str) -> str:
    if re.fullmatch(r'i:[a-z0-9]+(?:[-_.][a-z0-9]+)*', unit):
        return next((key for key, members in _GROUP.items() if unit[2:] in members), unit)
    key = ac.country(unit)
    if key == '??' or unit[:2] not in {'l:', 's:', '2:'}:
        raise ValueError(f'unrecognized collection: {unit!r}')
    return key


def combine(gen: Path, report: Path, commit: str, owners: str, shards: int, trees: int) -> dict:
    rels = ac.shards(gen)
    if not rels or len(rels) != shards or owners not in {'own', 'kinds', 'extent'}:
        raise ValueError('check shard count and ownership mode')
    # Some whole shards are filtered out. Validate the printed shard number,
    # not its position in the list of remaining shards.
    for rel in rels:
        manifest = gen / rel / 'manifest.json'
        if not re.fullmatch(r's[0-9]+', rel) or not manifest.is_file():
            raise ValueError(f'missing or unexpected shard: {rel}')
        m = json.loads(manifest.read_bytes())
        record = json.loads((report / (rel + '.json')).read_bytes())
        if (m.get('commit') != commit or m.get('exit') or m.get('shard') != int(rel[1:])
                or rel != f's{int(rel[1:]):02}' or record.get('family') != 'landact'
                or record.get('owners') != owners
                or m.get('verdicts', {}).get('routes', {}).get('emit') != record['trees']):
            raise ValueError(f'inconsistent scan: {rel}')
    result = ac.combine(report, rels, commit, gen, country_of=country)
    if trees <= 0 or result['total']['documents'] != trees:
        raise ValueError('check emitted tree count')
    result.update(family='landact', owners=owners)
    return result


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('gen', type=Path)
    p.add_argument('report', type=Path)
    p.add_argument('commit')
    p.add_argument('--owners', choices=('own', 'kinds', 'extent'), required=True)
    p.add_argument('--shards', type=int, required=True)
    p.add_argument('--trees', type=int, required=True)
    p.add_argument('--out', type=Path, required=True)
    args = p.parse_args(argv)
    if args.out.resolve() in {args.gen.resolve(), args.report.resolve()}:
        p.error('write combined tables separately')
    result = combine(args.gen, args.report, args.commit, args.owners, args.shards, args.trees)
    args.out.mkdir(parents=True, exist_ok=True)
    ac.tables(args.out, result)
    print(json.dumps(result['total'], sort_keys=True))


if __name__ == '__main__':
    main()
