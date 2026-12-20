"""Public admission, with no score, measured check or clearance taken from a submitter."""
from main import *
sys.path.insert(0,str(HERE.parent/'standard'))
from q import assess

def historical(obj):
 if type(obj['card'])==dict and obj['card'].get('profile')=='RuleSpan.F.v1':
  sys.path.insert(0,str(HERE.parent/'register'));from gateF import gradeF
  return gradeF(obj)
 if type(obj['card'])==dict and obj['card'].get('profile')=='RuleSpan.V.v1':
  sys.path.insert(0,str(HERE.parent/'register'));from gateV import gradeV
  return gradeV(obj)
 if type(obj['card'])==dict and obj['card'].get('profile')=='RuleSpan.S.v1':
  sys.path.insert(0,str(HERE.parent/'register'));from gateS import gradeS
  return gradeS(obj)
 if type(obj['card'])==dict and obj['card'].get('profile')=='Juris.stream.v1':
  sys.path.insert(0,str(HERE.parent/'register'));from gate8 import grade8
  return grade8(obj)
 r=run(obj);c=obj['card'];kind='lean' if type(c)==dict and c.get('kind')=='Lean' else 'z3'
 verified={};extra=[]
 if not r['codes']:
  e=r['evidence']
  if kind=='lean':
   assert e['real_checks']==42 and 'false law' in e['expected_failures']
   # Kernel includes all omitted-hypothesis countermodels and unmutated joint examples.
   verified.update(witness=True,necessary=True,kernel=True,axioms=True,no_native=True,no_sorry=True,L005=True,L016=True)
   extra=['Q-NO-LIVE-LINK','Q-NO-100-APPLICATIONS']
  else:
   assert len(e['steps'])==22
   verified.update(witness=True,L005=True,L012=True)
   # Every term is pinned to a value in this legacy fragment profile.
   extra=['L017']
 q=assess(kind,verified,[x for x in r['codes']+extra if x in ['L%03d'%i for i in range(1,20)]])
 r.update(quality=q,profile='v3+Q1')
 if not q['excellent'] or extra:
  r['codes']+=extra+['QUALITY'];r['result']='FAIL'
 assert not (r['result']=='PASS' or q['excellent']), 'Unapproved profile'
 return r

# Only exact independent profiles above can pass. No extra merits enrolled.
# Withhold on any outstanding objection: immutable enrollments must change first.
def grade(obj):
 from q3 import sealed3
 r=historical(obj)
 kind='lean' if r.get('profile') in ('Juris.stream.v1','RuleSpan.S.v1','RuleSpan.V.v1','RuleSpan.F.v1') or obj['card'].get('kind')=='Lean' else 'z3'
 r['quality_v1']=r['quality']; r['quality']=q=sealed3(kind,r['quality_v1'])
 if r['result']=='PASS':
  assert kind=='lean' and not r['codes'] and q['excellent'] and not q['failed'] and q['q']>=80
 else: assert r['result']=='FAIL' and r['codes'] and not q['excellent']
 if r.get('profile')=='v3+Q1':r['profile']='v3+Q3'
 return r

if __name__=='__main__':
 try:
  assert __debug__ and len(sys.argv)==3
  obj={'card':json.loads(P(sys.argv[2]).read_bytes(),object_pairs_hook=unique),'program':P(sys.argv[1]).read_bytes().decode()}
 except Exception:print('FAIL NO-CARD or unreadable input');sys.exit(2)
 try:r=grade(obj)
 except Exception as e:print('FAIL UNKNOWN',type(e).__name__);sys.exit(2)
 print(J(r));sys.exit(int(bool(r['codes'])))
