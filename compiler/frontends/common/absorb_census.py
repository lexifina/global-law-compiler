"""Whole-generation absorption census by country and unit, for any family (B1 rules v2, rule 6).

Generalised from compiler/frontends/repoact/census.py (glc-repo-act2, commit 8d7f21cc), which it credits; the
counting (count_doc) and the interval check (physical) keep that file's meaning so rates stay comparable:
  lost    = the document has a physical interval defect (gap, overlap, range, encoding) in its text owners;
  serious = the document has a high-confidence detector lead other than 'signature';
  closing = the document has only 'signature' high-confidence leads (closing-only).
Leads are for review, not adjudicated errors.

Differences from the repo-act file: the family is a parameter; shards are found by glob (s* and <unit>/s*, e.g.
court folders); manifest checks are optional; the unit comes from root ext.unit / ext.court / ext.collection, else
from --unit-from (a constant, or 'parent' = the shard's parent folder name); the country rule is pluggable and an
unknown unit is counted under '??' rather than raising; text ownership is each node's own text (segments minus
children), or with --owners kinds the repo-act rule (hull kinds instrument, division, decision, judgment own nothing); a Clopper-Pearson 95% upper bound on the serious rate and the
accept flags are added to countries.json.

    python -m compiler.frontends.common.absorb_census scan GEN REPORT COMMIT --family landprov [--shards s00,s01]
    python -m compiler.frontends.common.absorb_census combine GEN REPORT COMMIT
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import gzip
import hashlib
import json
import math
from pathlib import Path
import re

try:
    from compiler.tests.shared import absorb
except ImportError:  # tests put compiler/ on the path
    from tests.shared import absorb

HULLS = frozenset({'instrument', 'division', 'decision', 'judgment'})
SEPARATORS = ('\u0009\u000a\u000b\u000c\u000d\u0020\u0085\u00a0\u1680\u2000\u2001\u2002\u2003\u2004\u2005'
              '\u2006\u2007\u2008\u2009\u200a\u2028\u2029\u202f\u205f\u3000')
KEYS = ['documents', 'lost', 'serious_high', 'closing_only_high', 'any_high', 'any_low']
# accept thresholds (B1 rules v2): serious <= 0.5% with >= 600 documents, or CP upper bound <= 0.5%;
# lost == 0; closing-only <= 2%
SERIOUS_MAX, SERIOUS_MIN_DOCS, CLOSING_MAX = 0.005, 600, 0.02


def country(unit: str) -> str:
    """'2:eu' -> 'EU', 'l:cr' -> 'CR', 's:ar-b' -> 'AR', 'br-tst' -> 'BR'; anything else -> '??'."""
    m = re.fullmatch(r'[2lns]:([a-z]{2})(?:[-_.:].+)?', unit) or re.fullmatch(r'([a-z]{2})(?:[-_].+)?', unit)
    return m[1].upper() if m else '??'


def unit_of(root: dict, shard: Path, unit_from: str | None = None) -> str:
    ext = root.get('ext') or {}
    for k in ('unit', 'court', 'collection'):
        if isinstance(ext.get(k), str) and ext[k]:
            return ext[k]
    if unit_from == 'parent':
        return shard.parent.name
    if unit_from:
        return unit_from
    raise ValueError(f'no unit for tree {root.get("tree_id")} in {shard}: pass --unit-from')


def count_doc(high, low, faults) -> Counter:
    high = set(high)
    serious = high - {'signature'}
    out = Counter(documents=1, lost=int(bool(faults)), serious_high=int(bool(serious)),
                  closing_only_high=int(bool(high) and not serious), any_high=int(bool(high)),
                  any_low=int(bool(low)))
    out.update(high)
    return out


def _extent_cuts(rows):
    """Direct child extents per node. Role-marked pieces enclose descendants on the same text.

    As in glcv.checks.Index.extent, a plain segment is already an extent. For role-marked
    segments combine per text, including the children (even preceding a lone closing).
    The hull is a cut from the parent, never a grant of ownership inside a split node.
    """
    children = defaultdict(list)
    for row in rows[1:]:
        children[row.get('parent_key')].append(row)
    result = {}
    visiting = set()

    def extent(row):
        key = row['node_key']
        if key in result:
            return result[key]
        if key in visiting or len(visiting) >= 200:
            raise ValueError('cycle or excessive role nesting in census')
        parts = row['segments']
        if not any(len(seg) > 3 and seg[3] for seg in parts):
            result[key] = [(s, a, b) for s, a, b, *_ in parts]
        else:
            visiting.add(key)
            hull = {}
            for s, a, b, *_ in parts:
                lo, hi = hull.get(s, (a, b))
                hull[s] = min(a, lo), max(b, hi)
            for child in children.get(key, ()):
                for s, a, b in extent(child):
                    if s in hull:
                        lo, hi = hull[s]
                        hull[s] = min(a, lo), max(b, hi)
            visiting.remove(key)
            result[key] = [(s, a, b) for s, (a, b) in hull.items()]
        return result[key]

    return {k: [span for child in group for span in extent(child)] for k, group in children.items()}


def own_spans(rows, hulls=HULLS, owners='own') -> list:
    """(a, b, sha) text-owner spans. owners='own': each non-root node owns its segments minus its children's
    extents (nested court and act trees, where containers span their children; a role-marked child's extent
    encloses its descendants on the same text, as glcv.Index.extent); owners='kinds': every non-root
    node whose kind is not a hull owns all its segments (the repoact/census.py 8d7f21cc rule).
    owners='extent': subtract child extents, using only explicitly marked pieces on split nodes."""
    if owners == 'kinds':
        return sorted((a, b, s) for r in rows[1:] if r['kind'] not in hulls for s, a, b, *_ in r['segments'])
    kids = _extent_cuts(rows)
    out = []
    for r in rows[1:]:
        holes = sorted(kids.get(r['node_key'], ()))
        parts = r['segments']
        if owners == 'extent':
            parts = [seg for seg in parts if len(seg) > 3 and seg[3] is not None] or parts
        for s, a, b, *_ in parts:
            pos = a
            for hs, ha, hb in holes:
                if hs != s or hb <= pos or ha >= b:
                    continue
                if ha > pos:
                    out.append((pos, ha, s))
                pos = max(pos, hb)
            if pos < b or (owners != 'extent' and a == b and not holes):
                out.append((pos, b, s))
    return sorted(out)


def member_space(rows):
    """node_key -> member position when each copy of a repeated member file is its own coordinate space (H1,
    18 Dec 2026; as glcv census-v3.12), else None (the tree is one space). Requires a root (rows[0]) with no parent
    that lists distinct whole-number positions (ext.members), one plain segment per position (no role) and a text at
    two or more positions; and every other node names one of those positions (ext.member), cites only that
    position's text, and hangs from the root or from a node of the same position."""
    root = rows[0]
    members, sg = (root.get('ext') or {}).get('members'), root.get('segments')
    if (root.get('parent_key') or not isinstance(members, list) or not members or not isinstance(sg, list)
            or any(type(m) is not int for m in members) or len(set(members)) != len(members) or len(sg) != len(members)
            or any(not isinstance(s, (list, tuple)) or len(s) < 3 or not isinstance(s[0], str) or any(s[3:])
                   or type(s[1]) is not int or type(s[2]) is not int for s in sg)):
        return None
    texts = [s[0] for s in sg]
    if len(set(texts)) == len(texts):
        return None
    text_of, out = dict(zip(members, texts)), {}
    by_key = {r.get('node_key'): r for r in rows}
    for r in rows[1:]:
        m = (r.get('ext') or {}).get('member')
        if type(m) is not int or m not in text_of:
            return None
        if any(not isinstance(s, (list, tuple)) or len(s) < 3 or s[0] != text_of[m]
               or type(s[1]) is not int or type(s[2]) is not int for s in (r.get('segments') or [])):
            return None
        p = r.get('parent_key')
        if p != root.get('node_key') and ((by_key.get(p) or {}).get('ext') or {}).get('member') != m:
            return None
        out[r.get('node_key')] = m
    return out


def physical(rows, texts, data=None, hulls=HULLS, owners='own', members=False) -> list:
    """Interval defects (gap, overlap, range, encoding) of the text owners; the root owns nothing.
    texts: {sha: bytes} of the root's texts (a root may span several blobs), or a single sha with data.
    members=True (the Rule 6 screen, scan): a root that repeats a member file (member_space) has each copy checked
    against its own nodes only, so equal bytes in two files are not an overlap and a copy its own nodes leave
    uncovered is a gap. Callers that pass one member's nodes themselves (landprov held acts) keep members=False."""
    if not isinstance(texts, dict):
        texts = {texts: data}
    space = member_space(rows) if members and rows else None
    if space is None:
        return _defects(rows, texts, hulls, owners)
    defects = set()
    for m, s in zip(rows[0]['ext']['members'], rows[0]['segments']):
        mine = [rows[0]] + [r for r in rows[1:] if space[r.get('node_key')] == m]
        defects.update(_defects(mine, {s[0]: texts[s[0]]}, hulls, owners) if s[0] in texts else ['range'])
    return sorted(defects)


def _defects(rows, texts, hulls, owners) -> list:
    """physical() over one coordinate space: the owners' spans of every text in `texts`."""
    defects = set()
    by = defaultdict(list)
    for a, b, s in own_spans(rows, hulls, owners):
        if s not in texts or not 0 <= a <= b <= len(texts[s]):
            defects.add('range')
        else:
            by[s].append((a, b))
    for sha, blob in texts.items():
        try:
            blob.decode('utf-8')
        except UnicodeDecodeError:
            defects.add('encoding')
        pos = 0
        for a, b in sorted(by.get(sha, ())):
            if (a < len(blob) and blob[a] & 192 == 128) or (b < len(blob) and blob[b] & 192 == 128):
                defects.add('encoding')
            if a < pos and b > a:
                defects.add('overlap')
            if a > pos and blob[pos:a].decode('utf-8', 'surrogateescape').strip(SEPARATORS):
                defects.add('gap')
            pos = max(pos, b)
        if blob[pos:].decode('utf-8', 'surrogateescape').strip(SEPARATORS):
            defects.add('gap')
    return sorted(defects)


def cp_upper(k: int, n: int, conf: float = 0.95) -> float:
    """Two-sided 95% Clopper-Pearson upper bound (upper alpha/2 tail) on k/n, by bisection on the binomial CDF."""
    if n <= 0:
        return 1.0
    if k >= n:
        return 1.0
    tail = (1 - conf) / 2

    def cdf(p):  # P[X <= k]
        if p <= 0:
            return 1.0
        lq, lp = math.log1p(-p), math.log(p)
        return sum(math.exp(math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1) + i * lp + (n - i) * lq)
                   for i in range(k + 1))
    lo, hi = k / n, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if cdf(mid) > tail:
            lo = mid
        else:
            hi = mid
    return hi


def verdict(c: Counter) -> dict:
    n = c['documents']
    s, lost, cl = c['serious_high'], c['lost'], c['closing_only_high']
    ub = cp_upper(s, n)
    serious_ok = (n >= SERIOUS_MIN_DOCS and s / n <= SERIOUS_MAX) or ub <= SERIOUS_MAX if n else False
    return dict(documents=n, lost=lost, serious=s, closing_only=cl,
                serious_rate=s / n if n else None, serious_cp95_upper=ub,
                closing_rate=cl / n if n else None,
                accept=dict(serious=serious_ok, lost=lost == 0, closing=bool(n) and cl / n <= CLOSING_MAX))


def _hash(path: Path) -> str:
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def _pin() -> dict:
    return {'detector_sha256': _hash(Path(absorb.__file__)), 'census_sha256': _hash(Path(__file__))}


def _write(path: Path, obj) -> None:
    tmp = path.with_suffix(path.suffix + '.tmp')
    tmp.write_text(json.dumps(obj, sort_keys=True, indent=1) + '\n')
    tmp.replace(path)


def shards(gen: Path) -> list:
    """Shard folders (holding tables/) as paths relative to gen: s* and <unit>/s*, sorted."""
    found = [p for p in list(gen.glob('s*')) + list(gen.glob('*/s*')) if (p / 'tables').is_dir()]
    return sorted(str(p.relative_to(gen)) for p in found)


def _tag(rel: str) -> str:
    return rel.replace('/', '__')


def scan(gen: Path, rel: str, out: Path, commit: str, family: str, unit_from: str | None = None,
         check_manifest: bool = False, hulls=HULLS,
         owners: str = 'own') -> dict:
    d = gen / rel
    manifest = d / 'manifest.json'
    m = json.loads(manifest.read_bytes()) if manifest.exists() else None
    if check_manifest and (m is None or m.get('exit') or m.get('commit') != commit):
        raise ValueError(f'build mismatch: {d}')
    units = defaultdict(Counter)
    blobs, formats = absorb.Blobs(str(d)), absorb._formats(str(d))
    n = nodes = hits = 0
    seen, issues = set(), {}
    out.mkdir(parents=True, exist_ok=True)
    path = out / (_tag(rel) + '.tsv.gz')
    tmp = path.with_suffix('.tmp')
    with gzip.open(tmp, 'wt', encoding='utf-8', compresslevel=3) as f:
        print(*absorb.HIT_COLUMNS, sep='\t', file=f)
        for rows in absorb.iter_trees(str(d)):
            root = rows[0]
            tid = root['tree_id']
            if tid in seen:
                raise ValueError(f'tree split across the shard: {d} {tid}')
            seen.add(tid)
            unit = unit_of(root, d, unit_from)
            texts = {}
            for sha, a, b, *_ in root['segments']:
                data = blobs(sha)
                if data is None or a != 0 or b != len(data) or hashlib.sha256(data).hexdigest() != sha:
                    raise ValueError(f'text mismatch: {d} {tid}')
                texts[sha] = data
            faults = physical(rows, texts, None, hulls, owners, members=True)
            if faults:
                issues[tid] = {'unit': unit, 'issues': faults}
            th = absorb.scan_tree(rows, lambda h: texts.get(h) or blobs(h), family, rel, formats)
            n += 1
            nodes += len(rows)
            hits += len(th)
            for h in th:
                print(*(str(x).replace('\t', ' ').replace('\n', ' ').replace('\r', ' ') for x in h), sep='\t', file=f)
            units[unit].update(count_doc([h.cls for h in th if h.conf == 'high'],
                                         [h.cls for h in th if h.conf != 'high'], faults))
    if check_manifest and n != (m.get('verdicts', {}).get('routes', {}).get('emit', n)):
        raise ValueError(f'incomplete set: {d} {n}')
    tmp.replace(path)
    result = dict(**_pin(), commit=commit, family=family, shard=rel, owners=owners, hits_sha256=_hash(path),
                  manifest_sha256=_hash(manifest) if m is not None else None,
                  units=units, trees=n, nodes=nodes, hits=hits, issues=issues)
    _write(out / (_tag(rel) + '.json'), result)
    return result


def combine(out: Path, rels: list, commit: str, gen: Path | None = None, country_of=country) -> dict:
    pin = _pin()
    parts, units, countries, total = {}, defaultdict(Counter), defaultdict(Counter), Counter()
    nodes = hits = 0
    for rel in rels:
        path = out / (_tag(rel) + '.json')
        item = json.loads(path.read_bytes())
        man = gen / rel / 'manifest.json' if gen else None
        if (rel in parts or item['commit'] != commit or item['shard'] != rel
                or any(item[k] != v for k, v in pin.items())
                or item['hits_sha256'] != _hash(out / (_tag(rel) + '.tsv.gz'))
                or (man is not None and man.exists() and item['manifest_sha256'] != _hash(man))):
            raise ValueError(f'mismatched evidence: {rel}')
        counts = item['units']
        if (sum(v['documents'] for v in counts.values()) != item['trees']
                or sum(v['lost'] for v in counts.values()) != len(item['issues'])):
            raise ValueError(f'incomplete census: {rel}')
        for unit, record in counts.items():
            units[unit].update(record)
            countries[country_of(unit)].update(record)
            total.update(record)
        parts[rel] = _hash(path)
        nodes += item['nodes']
        hits += item['hits']
    if not parts:
        raise ValueError('empty census')
    return dict(**pin, commit=commit, shards=parts, countries=countries, units=units, total=total,
                hits=hits, nodes=nodes, verdicts={k: verdict(v) for k, v in sorted(countries.items())},
                total_verdict=verdict(total),
                note='High-confidence leads by document, not confirmed errors. Closing excludes documents with '
                     'serious leads. Lost = physical interval defects of text owners.')


def tables(out: Path, result: dict) -> None:
    _write(out / 'summary.json', result)
    _write(out / 'countries.json', {'commit': result['commit'], 'countries': result['verdicts'],
                                     'total': result['total_verdict'],
                                     'detector_sha256': result['detector_sha256']})
    classes = sorted(set(result['total']) - set(KEYS))
    for level in ['countries', 'units']:
        path = out / (level + '.tsv')
        tmp = path.with_suffix('.tmp')
        with tmp.open('w') as f:
            print(level, *KEYS, 'serious_candidate_pct', 'closing_only_candidate_pct', *classes, sep='\t', file=f)
            for k, c in sorted(result[level].items()):
                print(k, *(c.get(i, 0) for i in KEYS),
                      *(f'{100 * c.get(i, 0) / c["documents"]:.6f}' for i in KEYS[2:4]),
                      *(c.get(i, 0) for i in classes), sep='\t', file=f)
        tmp.replace(path)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('action', choices=['scan', 'combine', 'list'])
    p.add_argument('generation', type=Path)
    p.add_argument('report', type=Path, nargs='?')
    p.add_argument('commit', nargs='?')
    p.add_argument('--family', default='')
    p.add_argument('--shards', help='comma-separated shard paths relative to the generation (default: all)')
    p.add_argument('--unit-from', help="constant unit, or 'parent' for the shard's parent folder")
    p.add_argument('--check-manifest', action='store_true', help='require manifest exit 0, commit, emit count')
    p.add_argument('--owners', choices=['own', 'kinds', 'extent'], default='own',
                   help="'kinds' = repoact rule; 'extent' = role-aware cuts for split nodes")
    p.add_argument('--hulls', help='comma-separated container kinds that own no text (default: instrument, division, decision, judgment)')
    a = p.parse_args(argv)
    rels = a.shards.split(',') if a.shards else shards(a.generation)
    if a.action == 'list':
        print('\n'.join(rels))
        return
    if a.action == 'scan':
        for rel in rels:
            item = scan(a.generation, rel, a.report, a.commit, a.family, a.unit_from, a.check_manifest,
                        frozenset(a.hulls.split(',')) if a.hulls else HULLS, a.owners)
            print(item['shard'], item['trees'], item['nodes'], item['hits'], len(item['issues']), flush=True)
    else:
        result = combine(a.report, rels, a.commit, a.generation)
        tables(a.report, result)
        print(json.dumps(result['total_verdict'], sort_keys=True))


if __name__ == '__main__':
    main()
