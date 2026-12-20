"""Combine both complete scan.py aggregate shards. Never publish a partial table.
From detect/guards, after both scans have exited. Prints totals only.
"""
from pathlib import Path as P
import collections as C,csv,json,sys
G=['margin','gazette','brackets','references']
fields='n scope index unlocated fp tested pdf ocr digital unknown margin gazette brackets references union keep'.split()
def read(p):return json.loads(P(p).read_bytes())
def validate(k,r):
    assert set(r)==set(fields) and min(r.values())>=0
    assert r['n']==sum(r[s] for s in ['scope','index','fp','unlocated','tested'])
    assert r['tested']==r['union']+r['keep']==sum(r[s] for s in ['pdf','ocr','unknown','digital'])
    assert max(r[s] for s in G)<=r['union']<=sum(r[s] for s in G)
    if k!='Numbers and dates':assert not r['gazette'] and r['union']==sum(r[s] for s in G)
    if k!='Punctuation':assert not r['brackets']
    if k!='Dead references':assert not r['references']
    if k not in ('Repeated word','Numbers and dates','List numbering'):assert not r['margin']

def run():
    allrows=C.defaultdict(C.Counter);raw=C.Counter();summary=[];reasons=C.Counter()
    for i in (0,1):
        base='scan'+str(i);s=read(base+'.json');d=read(base+'.denom.json')
        assert s['complete'] and s['part']==i and s['snapshot']==d['snapshot']
        if i:assert s['snapshot']==summary[0]['snapshot']
        den={(k,l):n for k,l,n in d['rows']};raw.update(den)
        assert len(den)==len(d['rows'])==s['rows']
        tot=C.Counter()
        with open(base+'.csv') as f:
            for row in csv.DictReader(f):
                k,l=row.pop('kind'),row.pop('lang');r={s:int(v) for s,v in row.items()}
                validate(k,r);assert den.pop((k,l))==r['n']
                allrows[k,l].update(r);tot.update(r)
        assert not den and tot==C.Counter(s['totals'])
        for g in G:assert tot[g]==sum(n for label,n in s['reasons'].items() if label.startswith(g+':'))
        reasons.update(s['reasons']);summary.append(s)
    bykind=C.defaultdict(C.Counter);total=C.Counter();frame=C.Counter();paired=C.Counter()
    pairs={'Repeated word':['en'],'Punctuation':['en','fr'],'Dead references':['de','fr','et'],
           'List numbering':['pl'],'Numbers and dates':['en']}
    assert set(allrows)==set(raw) and {k for k,l in raw}==set(pairs)
    for (k,l),r in allrows.items():
        validate(k,r);assert raw[k,l]==r['n'];bykind[k].update(r);total.update(r)
        if l in {'en','fr','de','et','pl'}:frame.update(r)
        if l in pairs[k]:paired.update(r)
    with open('unread.csv.new','w') as f:
        w=csv.writer(f);w.writerow(['kind','lang']+fields)
        for (k,l),r in sorted(allrows.items()):w.writerow([k,l]+[r[s] for s in fields])
    j=dict(complete=True,shards=summary,units=sum(s['units'] for s in summary),snapshot=summary[0]['snapshot'],
           reasons=reasons,totals=total,by_kind=bykind,cross=frame,paired=paired,rows=len(allrows),
           languages=len(set(l for k,l in raw)),checks=sum(s['checks'] for s in summary))
    P('unread.json.new').write_text(json.dumps(j,indent=1)+'\n')
    P('unread.csv.new').replace('unread.csv');P('unread.json.new').replace('unread.json')
    print('OK independent denominators by shard and cell, partitions, bounds, totals, reason sums',
          j['units'],j['rows'],j['languages'],j['checks'])
    print('field order',' '.join(fields))
    for name,r in [*sorted(bykind.items()),('totals',total),('cross',frame),('paired',paired)]:
        print(name,' '.join(str(r[s]) for s in fields))
    print('overlap',sum(total[g] for g in G)-total['union'])
if __name__=='__main__':run()
