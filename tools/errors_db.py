#!/usr/bin/env python3
"""Build a small errors database with the same headline views as the lint server's (v_errors, v_total).

    python3 -I tools/errors_db.py --faults faults.jsonl [--flags flags.jsonl] --verdicts verdicts.csv \
        [--official official.csv] [--withdrawn withdrawn.txt] --out errors.duckdb

Inputs: fault lines written by the mechanical engine (faults.jsonl) or by tools/scan_modules.py (flags);
readers' verdicts (CSV: id,reader,verdict,saw_claim with verdict error | not_error | unsure and saw_claim
yes | no); optional official-page checks (CSV: id,url,shows with shows yes | no) and withdrawn ids (one
per line). Counting rule (docs/reproduce/confirm.md): a reading counts only if the reader did not see our
claim; one "not_error" rules a finding out; it is confirmed when two different readers say "error" or the
official page shows it; a withdrawn finding leaves the count. Needs the duckdb package.
"""
import argparse
import csv
import hashlib
import json
from collections import defaultdict

KINDS = {
    'extraWord': 'Repeated word', 'punctuation': 'Punctuation', 'figureSlip': 'Numbers and dates',
    'danglingRef': 'Dead references', 'refToInactive': 'Dead references', 'wrongReference': 'Wrong references',
    'failedAmendment': 'Wording', 'missingWord': 'Wording', 'duplicateDesignation': 'List numbering',
    'designationGap': 'List numbering', 'rangeGap': 'Gaps in coverage', 'expired': 'Past expiry',
    'staleName': 'Outdated name', 'languageMismatch': 'Language differences',
    # standalone modules (tools/scan_modules.py)
    'gaps': 'Gaps in coverage', 'impossible': 'Contradictions', 'contradictions': 'Contradictions',
    'penalty': 'Contradictions', 'board': 'Contradictions', 'nc-02': 'Numbers and dates',
}
COLUMNS = ('key', 'cc', 'level', 'lang', 'act', 'prov', 'part', 'kind', 'words', 'url', 'why', 'status',
           'scope', 'found_by')
VIEWS = """
create view v_errors as
  select key, cc, level, lang, act, prov, part, kind, words, url, why, status, scope, found_by,
         'read twice' as how
  from findings where status in ('copy', 'official') and scope in ('law', 'tax');
create view v_total as
  select count(*) filter (where how = 'read twice') as read_twice,
         0::bigint as certified,
         count(*) as total,
         (select count(*) from findings where status = 'flag') as not_read,
         (select count(*) from findings where status = 'once') as one_yes
  from v_errors;
create view v_errors_by_kind as
  select kind, count(*) as errors from v_errors group by 1 order by 2 desc;
"""


def lines(path):
    with open(path, encoding='utf-8') as f:
        for line in f:
            if line.strip():
                yield json.loads(line)


def from_fault(r):
    return dict(key=r['id'], cc=r.get('cc'), level=r.get('level'), lang=r.get('lang'), act=r.get('act_id'),
                prov=r.get('prov_id'), part='run', kind=KINDS.get(r['kind'], 'Wording'), words=r.get('words'),
                url=r.get('official_url'), why=r.get('explanation'), found_by=['script'])


def from_flag(r):
    key = hashlib.sha1(f"{r['module']}:{r['check']}:{r['file']}:{r['start']}".encode()).hexdigest()[:16]
    return dict(key=key, cc=None, level=None, lang=None, act=r['file'], prov=r['file'], part='modules',
                kind=KINDS.get(r['check'], 'Wording'), words=r['words'], url=None, why=r['reason'],
                found_by=['script'])


def status(key, votes, official, withdrawn):
    if key in withdrawn:
        return 'withdrawn'
    blind = {(reader, verdict) for reader, verdict, saw in votes.get(key, ()) if saw == 'no'}
    if any(v == 'not_error' for _, v in blind):
        return 'rejected'
    if official.get(key) == 'yes':
        return 'official'
    yes = {reader for reader, v in blind if v == 'error'}
    return 'copy' if len(yes) >= 2 else 'once' if yes else 'flag'


def build(rows, votes, official, withdrawn, out):
    import duckdb
    con = duckdb.connect(out)
    con.execute('create table findings (key varchar primary key, cc varchar, level varchar, lang varchar, '
                'act varchar, prov varchar, part varchar, kind varchar, words varchar, url varchar, why varchar, '
                'status varchar, scope varchar, found_by varchar[])')
    seen = set()
    for r in rows:
        if r['key'] in seen:
            continue  # one finding once, however many runs report it
        seen.add(r['key'])
        r = dict(r, status=status(r['key'], votes, official, withdrawn), scope='law')
        con.execute(f"insert into findings values ({','.join('?' * len(COLUMNS))})", [r[c] for c in COLUMNS])
    con.execute(VIEWS)
    return con


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('--faults', action='append', default=[])
    ap.add_argument('--flags', action='append', default=[])
    ap.add_argument('--verdicts', required=True)
    ap.add_argument('--official')
    ap.add_argument('--withdrawn')
    ap.add_argument('--out', required=True)
    a = ap.parse_args(argv)
    rows = [from_fault(r) for p in a.faults for r in lines(p)] + [from_flag(r) for p in a.flags for r in lines(p)]
    votes = defaultdict(list)
    with open(a.verdicts, encoding='utf-8', newline='') as f:
        for v in csv.DictReader(f):
            votes[v['id']].append((v['reader'], v['verdict'], v['saw_claim']))
    official = {}
    if a.official:
        with open(a.official, encoding='utf-8', newline='') as f:
            official = {o['id']: o['shows'] for o in csv.DictReader(f)}
    withdrawn = set()
    if a.withdrawn:
        with open(a.withdrawn, encoding='utf-8') as f:
            withdrawn = {x.strip() for x in f if x.strip()}
    con = build(rows, votes, official, withdrawn, a.out)
    print(con.sql('select * from v_total').fetchall())


if __name__ == '__main__':
    main()
