"""Edition evidence, stated expiry and change dates. Do not extrapolate in-force intervals."""
from .build import ROOT,query,national,span,source,add,esdate,bounded,grams
import datetime,collections,re

# Restrict to works chosen by subject. The slug is only a candidate generator:
# both short-title sections must give exactly the same title and enactment year.
WORKS='''mediation-act
singapore-convention-on-mediation-act
personal-data-protection-act
employment-claims-act
choice-of-court-agreements-act
apostille-act
international-child-abduction-act
community-disputes-resolution-act
family-justice-act
geographical-indications-act
electronic-transactions-act
foreign-limitation-periods-act
business-names-registration-act
carriage-by-air-montreal-convention-1999-act
contracts-rights-of-third-parties-act
compulsory-education-act
consumer-protection-fair-trading-act
competition-act
copyright-act
private-education-act
registration-of-births-and-deaths-act
multimodal-transport-act
merchant-shipping-maritime-labour-convention-act
early-childhood-development-centres-act
arbitration-act
adoption-of-children-act'''.split()

def editions():
    acts=collections.defaultdict(dict)
    for r in query('sg',"""(split_part(act_id,'/',1)='acts' and split_part(act_id,'/',2) in (select unnest(?))
        or split_part(act_id,'/',1)='acts-as-passed' and substr(split_part(act_id,'/',3),5) in (select unnest(?)))
        and regexp_matches(prov_id,'#sec:[1-9][0-9]*$')""",WORKS,WORKS):
        d=national('sg','en',r);n=r[1].split(':')[-1]
        assert n not in acts[r[0]];acts[r[0]][n]=d
    for name,u in acts.items():
        if not name.startswith('acts-as-passed/'):continue
        v=acts.get('acts/'+name.split('/')[2][4:]);year=name.split('/')[1]
        if not v or '1' not in u or '1' not in v:continue
        rx=r'(?m)^This Act (?:may be cited as|is) the ([^\n]{3,100}?Act '+year+r')\b'
        a,b=[re.search(rx,source(t['1'])) for t in [u,v]]
        if not (a and b and a[1]==b[1]):continue
        for n in sorted(u.keys()&v.keys()-{'1'}):
            x,y=source(u[n]),source(v[n]);heading=x.splitlines()[0]
            if heading!=y.splitlines()[0] or not heading.startswith('# '+n+'. '):continue
            h,g=grams(x),grams(y)
            if len(h&g)<18 or 2*len(h&g)<.7*(len(h)+len(g)):continue
            yield add(u[n],v[n],'edition_pair',a[1]+', same numbered section and heading',.97,
                support=[span(u['1'],a,1),span(v['1'],b,1)],year=year,
                same_bytes=x==y,sequence='as passed → held Acts; revision date and cause of differences unknown')

def expiries():
    rx=r'This (Act|section) shall (?:remain|continue) in force until the (\d+)(?:th|st|nd|rd) day of (\w+), (\d{4}),? and shall then expire\b'
    for d in bounded('ie',rx):
        if not d['act_id'].startswith('acts/'):continue
        for m in re.finditer(rx,source(d)):
            date=datetime.datetime.strptime(' '.join(m.groups()[1:]),'%d %B %Y').date().isoformat()
            yield add(span(d,m),None,'expiry_clause',m[0],.97,date,'stated until date',[d],scope=m[1],
                      extension='unknown; read full provision for savings and check subsequent law')

def effect(d,e,m):
    # Consecutive publisher annotations only; include both plus the date-setting final provision.
    rx=r'\n\n> Esta (?:modificación|disposición) entra en vigor el (\d+) de ([a-z]+) de (\d{4}), según establece la disposición final (\d+)[^\n]{0,80}'
    a=re.compile(rx).match(source(d),m.end())
    if not a:return
    r=query('es','act_id=? and prov_id=?',e['act_id'],e['act_id']+'#disp-final:'+a[4])
    if len(r)!=1:return
    clause=national('es','es',r[0]);head=source(clause).splitlines()[0]
    if not (head.startswith('## Disposición final ') and 'Entrada en vigor' in head):return
    yield add(d,e,'change_commencement',a[0].strip(),.94,esdate(a[3],a[2],a[1]),'publisher-stated change commencement',
              [span(d,m),span(d,a),clause],scope='attached change only; check final provision, exceptions and subsequent law')
