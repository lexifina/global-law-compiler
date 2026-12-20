# proof-id: pf-25acc80f1abc
# Independent explicit-state simulation. No solver or solver model imports.
from itertools import product
from pathlib import Path
import re

def expect(label,ok):
    print('PASS' if ok else 'FAIL',label)
    if not ok: raise ValueError(label)

def read(name):
    out={}
    for chunk in Path('sources/'+name+'.txt').read_text().split('@@')[1:]:
        key,text=chunk.split('\n',1)
        out[key]=' '.join(text.replace('\u2060','').split())
    return out
held=read('held28'); house=read('house28')
for n,words in {
 '41':['thirteen judicial circuits'], '610':['includes the courts of appeals'],
 '1291':['all final decisions','shall be limited to the jurisdiction'],
 '1292':['Interlocutory orders','jurisdiction of an appeal under section 1295'],
 '1294':['Except as provided in sections 1292(c), 1292(d), and 1295','circuit embracing the district'],
 '1295':['shall have exclusive jurisdiction','a compulsory counterclaim arising under','relating to patents'],
 '1631':['finds that there is a want of jurisdiction','if it is in the interest of justice','any other such court','could have been brought','shall proceed as if it had been filed'],
 '1254':['before or after rendition','may give binding instructions'],
 '2106':['vacate','may remand the cause']}.items():
    expect(n+' held and House text',all(w in held[n] and w in house[n] for w in words))
expect('official circuit table','Seventh Illinois, Indiana, Wisconsin.' in house['41'])
op=Path('sources/opinion.txt').read_text()
expect('recorded return and limiting rule', all(s in op for s in ['transferred the case back','transfer decision plausible','remand with instructions']))
# Local destination evaluations: self, other or neither. Lack of an available
# transferee has its own outcome here. Repeated states carry incoming status.
def run(views,plausible,justice,exception,oracle):
    current='F'; incoming=False; states=[]
    while (current,incoming) not in states:
        states.append((current,incoming)); i='FR'.index(current)
        if incoming and (plausible[i] or not exception[i]): return 'defer'
        candidate=views[i]
        if candidate==current: return 'accept'
        if candidate=='-' or not justice[i]: return 'stop'
        if oracle and candidate!=oracle: return 'invalid'
        current=candidate; incoming=True
    return ''.join(x for x,_ in states)+current
pairs=list(product([False,True],repeat=2))
found=[]; count=0
for args in product(product('FR-',repeat=2),pairs,pairs,pairs,[None,'F','R']):
    result=run(*args);count+=1
    if result.startswith('F'):found.append((args,result))
print('enumerated',count,'assignments; cyclic traces',found)
expect('unique cyclic setting in independent enumeration',found==[((('R','F'),(False,False),(True,True),(True,True),None),'FRFR')])
expect('no cycle survives objective destination filter',not any(x[-1] for x,_ in found))
expect('earliest decision, choice on finding want, concurrence',all(s in op for s in [
    'Seventh Circuit, not the Federal Circuit','a single decision upon concluding',
    'claim that was actually litigated did not arise under the patent laws']))
# Distinct derivation by sets of support paths, not solver predicates.
expect('historical hinge: district-court patent text',all('original jurisdiction of any civil action arising under any Act of Congress relating to patents' in t['1338'] for t in (held,house)))
expect('opinion: all theories, no new claim by consent',all(s in op for s in ['essential to each of those theories','no evidence of any consent','only one of several']))
def classify(paths):
    for claim in paths:
        if all('patent' in theory for theory in claim): return 'F'
    return 'R'
def claims(include_permission,qualifies):
    m=[{'patent'} if qualifies else {'ordinary'}]
    if include_permission: m.append({'permission'})
    return [m,[{'patent'},{'permission'}]]
traces=[]
for readF,readR,necessary in product([False,True],repeat=3):
    courts=tuple(classify(claims(read,necessary)) for read in (readF,readR))
    result=run(courts,(False,False),(True,True),(True,True),None)
    if result=='FRFR': traces.append((readF,readR,necessary))
expect('support-set reconstruction: unique isolated M split among eight',traces==[(True,False,True)])
expect('support-set reconstruction: full record selects Seventh',all(classify(claims(True,q))=='R' for q in (True,False)))
