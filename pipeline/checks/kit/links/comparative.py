"""Closed, manually identified source works and target topics. No cross-edition assumptions."""
from .build import add,national,query,span,source,db,ROOT
import re,collections

WORKS='''ug acts/2005/016-presidential-elections
ke elections judicature judicial-service criminal-procedure-code
my acts/1958/19-elections acts/1964/91-courts-of-judicature acts/1927/593-criminal-procedure-code
sg acts/criminal-procedure-code acts/presidential-elections-act acts/parliamentary-elections-act
tz acts/2005/002-judicial-service-act acts/1986/001-emergency-powers-act
ng electoral
bd act/1898/5
lk act/1981/015 act/1979/015 act/1981/002
au commonwealth-electoral-act-1918'''
TOPICS={
 'ug':{'elections':'60 61 63 74','presidency':'103 104 105 107 109'},
 'ke':{'elections':'38 88 89 90 101 177 182','presidency':'138 140','prosecution':'157',
       'movement':'39','judiciary':'161 162 166 168 171 173','parliament':'94'},
 'my':{'elections':'115 116 117 119','judiciary':'121 128','pardon':'42'},
 'sg':{'presidential elections':'17A 18 19B','parliament':'61','minority rights':'69',
       'criminal procedure':'9 11','pardon':'22P'},
 'tz':{'judiciary':'109 110A 112 113 118','emergency':'32'},
 'ng':{'commissions':'153 197','election tribunals':'285'},
 'bd':{'judiciary':'107','public service':'133'},
 'lk':{'elections':'89 97 103','civil disability':'81','judiciary':'136'},
 'au':{'parliament':'7 15 44 57','territories':'122'}}

def constitutional():
    for spec in WORKS.splitlines():
        cc,*acts=spec.split();book={'sg':'acts/constitution-of-the-republic-of-singapore','lk':'constitution/constitution'}.get(cc,'constitution')
        ns={n:topic for topic,nums in TOPICS[cc].items() for n in nums.split()};dests={}
        pre='sec' if cc in ('ug','ke','au','ng') else 'art'
        for row in query(cc,"act_id=? and prov_id in (select unnest(?))",book,[book+'#'+pre+':'+n.lower() for n in ns]):
            d=national(cc,'en',row);n=row[1].split(':')[-1].upper()
            assert re.search(r'(?m)^(?:# (?:Article )?)?'+n+r'(?:\.|\s)',source(d))
            assert n not in dests;dests[n]=d
        assert ns.keys()==dests.keys()
        unit='section' if cc in ('au','ng') else '(?:article|section)' if cc=='tz' else 'article'
        rx=r'(?i)\b'+unit+r' ([0-9]{1,3}[A-Z]?)(?:\([0-9]+\))? of the constitution\b'
        rows=query(cc,'act_id in (select unnest(?)) and regexp_matches(text,?)',acts,rx)
        for row in rows:
            d=national(cc,'en',row)
            for m in re.finditer(rx,source(d)):
                n=m[1].upper()
                if n not in ns:continue
                yield add(span(d,m),dests[n],'constitutional_reference','Explicit citation: '+m[0],.96,
                    support=[d],topic=ns[n],implementation='unknown; check edition including renumbering and amendments')
