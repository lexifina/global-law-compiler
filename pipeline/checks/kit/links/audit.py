"""Deterministic balanced retrieval for review. IDs only, no redistributed text."""
import json,hashlib,collections,sys
from . import pairs,TABLES

def fingerprint(row):
    return hashlib.sha256(json.dumps(row,sort_keys=True).encode()).hexdigest()

def stratum(table,row):
    if table=='language':return row['doc']['cc'],row['second']['lang']
    if table=='families':return row['doc']['cc'],row['second']['cc']
    if table=='treaty' and row['kind'].startswith(('schedule_', 'printed_')):
        return row['kind'],json.loads(row['details'])['instrument']
    if table=='treaty':return row['kind'],(row['doc'] if row['kind']!='subject_pair' else row['second'])['act_id']
    if table=='decision':return row['kind'],json.loads(row['details'])['held_provision']
    return row['kind'],row['doc']['cc']

def sample(table,n=40):
    groups=collections.defaultdict(list)
    for row in pairs(table):groups[stratum(table,row)].append(row)
    for rows in groups.values():rows.sort(key=fingerprint,reverse=True)
    out=[]
    while len(out)<n and any(groups.values()):
        for key in sorted(groups):
            if groups[key]:out.append(groups[key].pop())
            if len(out)>=n:break
    return out

FAMILIES={'G':'en de nl sv af','R':'es fr pt it','T':'kk','S':'sl sk cs pl ru','U':'fi et','B':'rw nr nso ss st tn ts ve xh zu',
          'I':'hi si','A':'id fil','J':'ja','K':'ko','C':'ga','M':'mt','D':'ta'}
LANG={l:f for f,ls in FAMILIES.items() for l in ls.split()}

def family(row):
    return '/'.join(dict.fromkeys(LANG[d['lang']] for d in (row['doc'],row['second']) if d))

def reviewed():
    import pyarrow.parquet as pq
    from . import DATA
    return pq.read_table(DATA/'review.parquet').to_pylist()

def metrics():
    stats=collections.defaultdict(lambda:collections.Counter())
    for r in reviewed():
        stats[r['table']][r['family']]+=1
    return dict(stats)

if __name__=='__main__':
    for table in sys.argv[1:] or TABLES:
        for i,row in enumerate(sample(table),1):
            print(table,i,fingerprint(row),*stratum(table,row))
