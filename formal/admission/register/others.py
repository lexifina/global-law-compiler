from pathlib import Path as P
import json,hashlib as H,gzip,subprocess
D=P('proofs/register');L=[]
def check(name,path,tests,split=None):
 raw=P(path).read_text();s=raw.split(split)[0] if split else raw;name='Case'+name;f=(D/(name+'.lean'));f.write_text(s+'\n'+tests+'\n');L.append([name,path,H.sha256(raw.encode()).hexdigest()]);
check('Kit','kit/formal/Core.lean','''
example := steady [⟨91,some 136⟩,⟨136,some 181⟩] 134 (by decide)
example := boundaries 2009 7 (by decide) (by decide)
-- ID 5, arithmetic inputs only (no assertion that the addends are votes)
example := overOthers 4 6 true (by decide)
example (v t : Nat) (s : Bool) : majority v t s = true ↔ (if s then v > t-v else v ≥ t-v) := by
  unfold majority; cases s <;> simp <;> omega
''')
check('Seats','formal-wave/wlform-lean/evidence/Seats.lean','''
-- L2 excess 1 resident above last row, Spain art.179(1).
example := paired 25 1 1 (by decide)
example := rounded 25 1 (by decide)
''')
check('Bulk','formal-bulk/Replay.lean','''
-- projections ID 20: dependency link between upper and lower bound; see Witness.lean
example := cycleCert_sound [(1,0),(0,1)] 1 0 [1] (by decide)
example := endCert_sound [(1,0)] 1 0 [0] [1] (by decide)
example := swallow_spec 91 135 136 180 (by decide)
''','def main')
check('Sign','formal/Control.lean','''
example := checked (cert:=weekday_spec 2009 7 14 1 (by decide)) (sign:=false) (by decide)
''','theorem q_')
q=json.load(open('macro/birth/admission/insured.json'))
for r in q['anchors']:
 p=P('macro')/r['path'];assert H.sha256(p.read_bytes()).hexdigest()==r['file'];a,b,d=r['uncompressedToken'];assert H.sha256(gzip.open(p,'rb').read()[a:b]).hexdigest()==d
L.append(['Birth assumptions',q['scope'],q['limits'],[(r['path'],r['file'],r['uncompressedToken'])for r in q['anchors']]])
check('Birth','macro/birth/Birth.lean','''
-- ID insured, supplied profile 0 and fixed independent responses for JP/BR and reverse.
def jt : Law := ⟨True,True,id⟩
def bt : Law := ⟨False,False,id⟩
example := insured jt jt True True (by simp [jt,fits])
example := insured bt bt False False (by simp [bt,fits])
''')
line=list(open('/data/lint/intl/corpora/un-treaties/wl0-un-status-evidence.jsonl','rb'))[39];r=json.loads(line);assert r['locator']=='III-3'
for c in ['JP','BR']:
 assert any('ratification'in f['column_as_published'].lower()and 'signature'not in f['column_as_published'].lower()and f['value_as_published'].strip() for p in r['applicability'] if p['iso_alpha2']==c for f in p['fields'])
L.append(['Relay','wl0-un-status-evidence.jsonl line 40 III-3',H.sha256(line).hexdigest()])
check('Relay','macro/Relay.lean','''
open Macro
-- Two-country restriction to observed marked fields, not a claim of treaty status.
-- false=BR true=JP, chapter III only, No loss budget.
def shared (_ _ : Bool) (ch : Nat) := ch = 3
def marked : Many 0 (fun ch : Nat => ch = 3) := ⟨[3],by decide,by decide,by simp⟩
example := survivor marked [] (by decide)
def both : Robust [false,true] shared 0 0 := by
  intro x _ y _ ne; exact Or.inl ⟨ne,marked⟩
example := robust_criterion _ _ _ _ both
example := criterion_suffices _ _ _ _ (robust_criterion _ _ _ _ both)
example := relay_bound _ _ _ _ both
example := exact_criterion [false,true] shared 0 0 (by decide)
''')
(D/'cases.json').write_text(json.dumps(L,indent=1))
