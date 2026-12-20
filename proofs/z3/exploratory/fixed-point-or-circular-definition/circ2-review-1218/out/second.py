# proof-id: pf-f03b357ddc84
# No imported solver formulas. Infer the option graph from the actual XML.
import re,xml.etree.ElementTree as ET,hashlib
from pathlib import Path
root=Path('sources')
def test(name,cond):
    print('PASS' if cond else 'FAIL',name)
    if not cond: raise ValueError(name)
def clean(s):return ' '.join(s.replace('’',"'").split())
def split(file):
    return {a:clean(b) for a,b in [p.split('\n',1) for p in (root/file).read_text().split('@@')[1:]]}
held=split('held.txt');live=split('online.txt')
for num,phrases in {
 '5104C':['in succession with respect to a claim'],
 '5107':['approximate balance of positive and negative evidence'],
 '5108':['the Secretary shall readjudicate the claim taking into consideration all of the evidence of record'],
 '5110':['either alone or in succession',"Board of Veterans' Appeals issues a decision",'the date of the filing of the initial application'],
 '7103':['final unless the Chairman orders reconsideration'],
 '7104':['one review on appeal','Except as provided in section 5108'],
 '7105':['5104, 5104B, or 5108','Notices of disagreement shall be filed with the Board'],
 '7252':["exclusive jurisdiction to review decisions of the Board of Veterans' Appeals"]}.items():
    test(num+' excerpts held + House',all(x in held[num] and x in live[num] for x in phrases))
for row in Path('hashes').read_text().splitlines():
    h,name=row.split()
    if name.endswith('.xml'):test(name,hashlib.sha256((root/name).read_bytes()).hexdigest()==h)
def paras(key):
    return [clean(''.join(p.itertext())) for p in ET.parse(next(root.glob('*sec'+key+'.xml'))).iter('P')]
rows=[p for p in paras('3-2500') if 'Following notice of a decision' in p]
test('three decision classes',len(rows)==3)
links=set()
for row in rows:
    prior,options=row.split(', the claimant may ')
    for typ,label in [('initial claim','I'),('supplemental claim','S'),('higher-level review','H'),('appeal to the Board','B')]:
        if typ in prior:
            for word,target in [('supplemental claim','S'),('appeal to the Board','B'),('higher-level review','H')]:
                if word in options: links.add(label+target)
print('administrative options:',sorted(links))
def reach(edges):
    r=set(edges)
    while True:
        q=r|{a+d for a,b in r for c,d in r if b==c}
        if r==q:return q
        r=q
# Isolate requested two-body circuit, not the S self-edge or HLR.
path={x for x in links if 'H' not in x and x[0]!=x[1]}
test('reachable alternating circuit','IB' in links and 'BB' in reach(path) and 'BB' not in links)
for edge in ['BS','SB']:test('cut '+edge,'BB' not in reach(path-{edge}))
test('new evidence and agency assignment',any('the agency of original jurisdiction will readjudicate' in p and 'new and relevant' in p for p in paras('3-2501')))
test('date protection text',any('whichever is later' in p and 'in succession' in p for p in paras('3-2500')))
test('agency addresses return', 'a feature of the statute' in clean((root/'FR.txt').read_text()))
