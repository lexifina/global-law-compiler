"""Compare the eight-pair count export to a separate ledger GROUP BY.
From work/detect/guards, after unread_pairs.py. Default checks SAME ledger;
--recorded uses independent counts recorded before its refresh.
"""
from test_guards import *

def check():
    j=read('unread_pairs.json'); d=db()
    assert j['complete'] and j['rows']==8 and j['units']==5094
    if j.get('prefix'):
        assert j['snapshot'][str(L)]==j['prefix']['snapshot'][str(L)]
    if sys.argv[1:]==['--recorded']:
        d.close();assert j['snapshot'][str(L)]==[587279159,1797486500228881289]
        raw=dict(zip(PAIRS,[231844,34969,62926,17231,200294,90184,5877,25132],strict=True))
        print('Using recorded denominators from before refresh, NOT live ledger')
    else:
        assert len(sys.argv)==1
        assert j['snapshot'][str(L)]==[L.stat().st_size,L.stat().st_mtime_ns]
        raw={(k,l):n for k,l,n in d.execute(f"""select kind,lang,count(*)
            from '{L}' where not ambiguous and scope='law' and status='flag'
            and (kind,lang) in {PAIRS} group by 1,2""").fetchall()}
        d.close();assert j['snapshot'][str(L)]==[L.stat().st_size,L.stat().st_mtime_ns]
    assert sum(raw.values())==668457 and len(raw)==8
    total=C.Counter();gs=['margin','gazette','brackets','references']
    with open('unread_pairs.csv') as f:
        for row in csv.DictReader(f):
            k,l=row.pop('kind'),row.pop('lang')
            r={s:int(v) for s,v in row.items()};assert min(r.values())>=0
            assert raw.pop((k,l))==r['n']==sum(r[s] for s in 'scope index fp unlocated tested'.split())
            assert r['tested']==r['union']+r['keep']==sum(r[s] for s in 'pdf ocr unknown digital'.split())
            assert max(r[s] for s in gs)<=r['union']<=sum(r[s] for s in gs)
            if k!='Numbers and dates':assert not r['gazette'] and r['union']==sum(r[s] for s in gs)
            if k!='Punctuation':assert not r['brackets']
            if k!='Dead references':assert not r['references']
            if k not in ('Repeated word','Numbers and dates','List numbering'):assert not r['margin']
            total.update(r)
    assert not raw and total==C.Counter(j['totals'])
    for g in gs:assert total[g]==sum(n for s,n in j['reasons'].items() if s.startswith(g+':'))
    print('OK: 8 ledger counts; CSV partitions, union bounds, reason sums and JSON totals; overlap',sum(total[s] for s in gs)-total['union'])
    print(total)

if __name__=='__main__':check()
