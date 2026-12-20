from plant import *
def probe(which):
 a=next(deck())[1];s=['§8 [gb]: person must file if age < 18 years']
 if which=='field':s+=['§9 [gb]: person field file if age >= 18 years','§10 [gb]: person must not file if age < 18 years']
 if which=='except':s=[s[0]+'; unless age < 18 years; except §9','§9 [gb]: person exception file if age >= 40 years']
 if which=='needs':s=[s[0].replace('18','50')+'; requires §9; requires §10','§9 [gb]: person condition file if age < 18 years','§10 [gb]: person condition file if age >= 18 years']
 if which=='cycle':s=[s[0]+'; subject to §9','§9 [gb]: person may file if age < 21 years; subject to §8']
 if which=='missing':s+=[s[0].replace('§8','§9').replace('must','must not'),'§55 [gb]: unparsed']
 if which=='day':s[0]+=' and date = 2026-05-01';s+=[s[0].replace('§8','§9').replace('must','must not').replace('-01','-02')]
 if which=='time':s+=[s[0].replace('§8','§9').replace('must','must not')]
 if which=='person':s+=[s[0].replace('§8','§9').replace('must','must not').replace('person','seller')]
 if which=='unit':s[0]+='; result capacity >= 5 seats';s+=[s[0].replace('§8','§9').replace('capacity >= 5 seats','service < 5 months')]
 if which=='place':s+=[s[0].replace('§8','§9').replace('must','must not').replace('gb','nz')]
 ids=[f'test{i}' for i in range(len(s))];p=extract(dict(a,independent_schedule=True,schedule=ids,pp=[dict(prov_id=k,text=v) for k,v in zip(ids,s)]))
 if which=='time':p.rules['§9'].when='renewal'
 e=Engine(p);rows=[e.answer(q) for q in limited(p)];print(which,[r.get('reason',r['verdict']) for r in rows]); assert not any(r['hit'] for r in rows)
 if which=="cycle":assert p.drop["invalid reference graph"] and not rows
 if which in ('field','except','needs','missing'):assert rows and all(r['verdict']=='UNKNOWN' for r in rows)
 if which in ('field','except','needs'):assert not any(r['signal'] for r in rows)
if __name__=='__main__':
 for k in 'field except needs cycle missing day person unit place time'.split():probe(k)
