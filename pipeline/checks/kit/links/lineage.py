"""Statutorily evidenced reception and more conservative text-only families."""
from .build import pick,span,query,source,grams,add,national
import re

# Number in Part 2 of SG First Schedule, held SG key, UK chapter, edition title.
BASES=[(3,'factors','Vict/52-53/45','Factors Act 1889'),
 (4,'partnership','Vict/53-54/39','Partnership Act 1890'),
 (5,'marine-insurance','Edw7/6/41','Marine Insurance Act 1906'),
 (8,'misrepresentation','1967/7','Misrepresentation Act 1967'),
 (9,'unfair-contract-terms','1977/50','Unfair Contract Terms Act 1977'),
 (10,'sale-of-goods','1979/54','Sale of Goods Act 1979'),
 (12,'minors-contracts','1987/13','Minors’ Contracts Act 1987')]

def sections(cc,key):
    rows=query(cc,"act_id=? and regexp_matches(prov_id,'#sec:[0-9]+$')",key)
    out={int(r[1].split(':')[-1]):national(cc,'en',r) for r in rows};assert len(out)==len(rows)
    return out

def reception():
    law='acts/application-of-english-law-act#'
    basis,sched=[pick('sg','en',law+n) for n in ('sec:4','sch:1')]
    assert 'as at 12 November 1993' in source(basis) and 'Part 3' in source(basis)
    for item,slug,chap,title in BASES:
        key='acts/'+slug+'-act';history=pick('sg','en',key+'#legislative-history')
        assert title in source(history).replace(',','') and 'Application : 12 November 1993' in source(history)
        line=re.search(r'(?m)^'+str(item)+r'\. [^\n]*?c\.'+chap.split('/')[-1]+r' [^\n]+(?:\n\nAct [0-9]+)?',source(sched))
        assert line and title.split()[0] in line[0] and title[-4:] in line[0]
        a,b=sections('sg',key),sections('gb','ukpga/'+chap)
        for n in sorted(a.keys()&b.keys()):
            if item==10 and n in (22,25) or item==9 and (n==1 or 15<=n<=25) or item==12 and n in (1,4):continue
            x,y=source(a[n]),source(b[n]);z=y.split('\n---\n',1)
            if len(z)!=2 or 'title: '+title+', s. '+str(n)+'\n' not in z[0]:continue
            if not y or not x.startswith('# '+str(n)+'. ') or not re.search(r'(?m)^# '+str(n)+r' ',z[1]):continue
            g,h=grams(x),grams(z[1]);count=len(g&h)
            if count<15 or 2*count<.72*(len(g)+len(h)):continue
            yield add(a[n],b[n],'received_act',f'{title}, First Schedule Part 2 item {item}; same section number, {count} shared body triples',
                .97,'1993-11-12','statutory reference snapshot',[basis,span(sched,line),sched,history],
                parent=b[n]['act_id'],parent_scope='act as at snapshot, NOT the linked UK edition; subject to s.4, First Schedule exceptions, Part 3 amendments and local law; no subsection equivalence')
