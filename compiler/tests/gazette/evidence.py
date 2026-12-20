"""Consolidate in-memory absorb_census counts; compare frozen hits before review.

A worker writes countN.json (country -> counts), bN.tsv (frozen trees and
hits only), and N.rc (decimal return code). Documents count expanded files,
not eligible rows; multiple trees can be emitted per row. Only deterministic
hit columns are compared. No excerpts or party details enter the summary.
"""
from collections import Counter, defaultdict
import csv
import json
import re

from compiler.frontends.common.absorb_census import KEYS, _hash, _pin


def _rates(c):
    n = c['documents']
    return {**c, **{k: c[k] for k in KEYS},
            'serious_rate': c['serious_high'] / n if n else None,
            'closing_rate': c['closing_only_high'] / n if n else None,
            'lost_rate': c['lost'] / n if n else None}


def aggregate(root, workers, expected, *, index_only=None):
    """Require successful, internally consistent counts across the full eligible frame."""
    # Index-only must also be independently verified against the holding,
    # not inferred from missing local files or from the worker log alone.
    pending = dict(index_only or {})
    countries, total, files = defaultdict(Counter), Counter(), {}
    for i in range(workers):
        path = root / f'count{i}.json'
        if (root / f'{i}.rc').read_text().strip() != '0':
            raise ValueError(f'{i}: failed worker')
        files[path.name] = _hash(path)
        rows = json.loads(path.read_text())
        excluded = Counter()
        if any(v.get('errors') for v in rows.values()):
            if not pending:
                raise ValueError(f'{i}: unexpected errors')
            log = root / f'{i}.log'
            files[log.name] = _hash(log)
            for m in re.split(r'(?m)^ERROR ', log.read_text())[1:]:
                spec = re.fullmatch(r'(\d+) 0', m.splitlines()[0])
                ref = pending.pop(int(spec[1]), None) if spec else None
                if not ref or 'AssertionError: stage/src' + ref[1] not in m.splitlines():
                    raise ValueError(f'{i}: unverified error')
                excluded[ref[0]] += 1
            if set(excluded) - set(rows):
                raise ValueError(f'{i}: unmatched gap')
        for cc, record in rows.items():
            c = Counter(record)
            if excluded[cc] and excluded[cc] == c['errors']:
                c['index_only'] = c.pop('errors')
            n = c['documents']
            if (not set(KEYS).issubset(record) or c['errors'] or n != c['trees']
                    or c['trees'] + c['profile'] + c['index_only'] < c['eligible']
                    or any(not isinstance(x, int) or x < 0 for x in c.values())
                    or max(c['any_high'], c['any_low'], c['lost']) > n
                    or c['any_high'] != c['serious_high'] + c['closing_only_high']):
                raise ValueError(f'{i}: inconsistent counts for {cc}')
            countries[cc].update(c)
            total.update(c)
    if pending or not total['documents'] or total['eligible'] != expected:
        raise ValueError('incomplete scope')
    return dict(**_pin(), workers=files, owners='kinds', total=_rates(total),
                countries={k: _rates(c) for k, c in sorted(countries.items())},
                note='Rates are document-level detector leads, not confirmed error rates or acceptance. '
                     'Serious excludes signature-only; closing counts only signature-only. '
                     'Lost counts documents with any physical ownership defect.')


def compare(root, workers, stores, expected):
    """Prove equal tree sets (including zero-hit trees) and exact hit multisets."""
    census = Counter()
    for i in range(workers):
        with (root / f'b{i}.tsv').open() as f:
            census.update(tuple(row.rstrip('\n').split('\t')) for row in f)
    trees = {k for k in census if len(k) == 1}
    if (len(stores) != 2 or len(trees) != expected or any(census[t] != 1 for t in trees)
            or any((t[0],) not in trees or len(t) not in (1, 5) for t in census)):
        raise ValueError('incomplete or duplicate draw')
    fields = ('tree_id', 'node_key', 'cls', 'conf', 'offset')
    for stats, hits in stores:
        with stats.open() as f:
            draw = Counter((json.loads(line)['tree_id'],) for line in f)
        with hits.open() as f:
            for row in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
                draw[tuple(row[k] for k in fields)] += 1
        if draw != census:
            raise ValueError(f'{stats}: missing {(census-draw).total()}, extra {(draw-census).total()}')
    return dict(documents=expected, hits=census.total()-expected, stores=len(stores))
