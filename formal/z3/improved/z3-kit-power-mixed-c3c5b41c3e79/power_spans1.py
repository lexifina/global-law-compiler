"""Literal anchors only. Human-selected, unblinded."""
from hashlib import sha256
from pathlib import Path
H=lambda b:sha256(b).hexdigest()
# actor, context, topics. Not sufficient conditions. JP has a separate subject file.
lex={
'in':('Parliament','Subject to the provisions of this Constitution',{'electoral rolls':'preparation of electoral rolls','constituency delimitation':'delimitation of constituencies'}),
'za':('National Assembly','except the power to amend the Constitution',{'constitutional amendment':'(i) to amend the Constitution','Schedule 4 law outside Schedule 5':'but excluding, subject to subsection (2), a matter within a functional area listed in Schedule 5'}),
'ke':('Parliament','except under authority conferred by this Constitution or by legislation',{'constitutional amendment':'pass amendments to this Constitution','county boundary alteration':'alter county boundaries as provided for in this Constitution'}),
'br':('União','Lei complementar poderá autorizar os Estados',{'civil legislation':'direito civil','electoral legislation':'eleitoral'}),
'jp':('国会','国の唯一の立法機関',{'election districts':'選挙区','voting methods':'投票の方法'})}

def document(d):
 assert d['part']=='national' and 'constitution' in d['act_id'] or d['act_id']=='constituicao' and d['part']=='national'
 root=Path('/data/lint/corpora');p=(root.parent/d['file']).resolve();assert p.is_relative_to(root)
 raw=p.read_bytes();assert H(raw)==d['sha'] and 0<=d['start']<d['end']<=len(raw)
 raw[d['start']:d['end']].decode();return raw

def mark(d,b,token):
 s=token.encode();p=b.index(s,d['start'],d['end']);return dict(doc=d['file'],full=H(b),lo=p,hi=p+len(s),text=token,slice=H(s))

def inspect(q):
 d=q['doc'];e=q['second'];c=d['cc']
 if d['part']=='packet':
  assert e['part']=='packet' and q['law']=='Parallel citation identity only'
  return dict(kind='packet',reason='Packet paths are not authenticated file locators; no text credit. No unlisted labels inferred.')
 a= document(d); actor,guard,topics=lex[c];task=q['scope'].split(', all other')[0]
 assert task in topics and (e is not None)==(c=='jp') and 'no delegation' in q['scope']
 e=e or d;b=document(e);subject=topics[task]
 marks={'actor':mark(d,a,actor),'context':mark(d,a,guard),'topic':mark(e,b,subject)}
 if c=='jp':marks['bridge']=mark(e,b,'法律でこれを定める')
 if c=='za' and task.startswith('Schedule'):marks['included']=mark(e,b,'within a functional area listed in Schedule 4')
 tests={}
 for k,t in marks.items():
  f,raw=(d,a) if t['doc']==d['file'] else (e,b)
  assert t['full']==f['sha'] and raw[t['lo']:t['hi']].decode()==t['text']
  # Test literal presence separately from digest: all occurrences in a single file.
  token=t['text'].encode();stop=f['end'];start=f['start'];seg=raw[start:stop]
  fault=seg.replace(token,b'_'*len(token));stable=seg[:t['lo']-start]+seg[t['lo']-start:t['hi']-start]+b'_'*(stop-t['hi'])
  assert token not in fault and token in stable and stable!=seg
  tests[k]=dict(masked=H(fault),tail_changed=H(stable),prediction=[False,True],seen=[token in fault,token in stable])
 return dict(kind='national',topic=task,actor_literal=actor,actor_supplied=q['rules']['grants'][0]['actor'],marks=marks,
    tests=tests,reason='Two proposed slots, completeness, all other conditions and exclusion of delegation are not derived by these strings. Topic is outside the solver statement.')
