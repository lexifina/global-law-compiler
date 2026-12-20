"""Non-mutating decomposition of blind sample misses from frozen masked joins."""
import json,sys
from pathlib import Path
from collections import Counter
h=Path(__file__).resolve().parent
sys.path.insert(0,str(h.parent/'broad'/'blind'));import rate
rate.root=h
get=lambda k:json.loads((h/(k+'.json')).read_bytes())
g=get('../bulk');Y=rate.labels()[0];deck=get('deck');layers=[get(k)['question'] for k in ('extra','literal','locus','transit')];V=g['transit']['union']['classes'];U=get('joins')['questions'];Z=g['fresh'];assert len(Y)==Z['eligible']==len(deck) and not Z['repeats']
P={t['type']:t['lang_filter'] for t in g['types'] if 'lang_filter' in t};out={};extra={}
seen={(t['type'],k.split('|')[-1]) for t in g['types'] for k in t.get('reader_facts',{}).get('groups',{})}
for x in 'LRTCD':
 c=Counter();D=Counter();M=Counter();N=Counter();S=Counter();H=Counter();Bottleneck=Counter()
 for i,a in Y.items():
  if x not in a:continue
  d=deck[i-1];l=d['lang'];q=set(d['questions'])|set(U.get(str(i),[]));
  for layer in layers:q.update(layer[str(i)])
  q={k for k in q if V.get(k)==x or (x=='T' and k=='fbwindow')}
  if not q:key='no_question';M[l]+=1
  elif any(l in P[k]['reader_and_machine_pass'] for k in q):key='kept'
  elif any(l in P[k]['machine_only_pass'] for k in q):key='reader_out';H[l]+=1
  else:key='machine_out'
  if key=='reader_out':
   unseen=sorted(k for k in q if l in P[k]['machine_only_pass'] and (k,l) not in seen)
   Bottleneck[' '.join(unseen)+'|'+l if unseen else 'all_failed']+=1
  c[key]+=1
  if x=='C':
   B=d['cit'];D['with' if B else 'without']+=1
   if not q:
    N['some_j' if any(r[-1] for r in B) else 'no_j' if B else 'no_span']+=1
    S['+'.join(sorted(set(str(r[-2]) for r in B))) or 'no_span']+=1
 n=sum(c.values());s=Z['submitted'][x]['recall'];m=Z['machine'][x]['recall'];r=Z['reader'][x]['recall'];assert [n-c['no_question'],n]==s and s[0]-c['machine_out']==m[0] and m[0]-c['reader_out']==r[0]==c['kept']
 out[x]=dict(c);print(x,dict(c),M.most_common(3),H.most_common(3));extra[x]={'no_question_lang':M,'reader_out_lang':H,'unread_options':Bottleneck};assert sum(Bottleneck.values())==c['reader_out'];print('options',Bottleneck.most_common(5))
 if x=='C':
  print(D,N,S);extra['cit']={'all_C':D,'missing_C':N,'missing_by_status':S}
p=h/'losses.json';t=p.with_suffix('.tmp');t.write_text(json.dumps({'snapshot':g['t'],'basis':'534 short clauses. Disjoint losses within family. cit: exact nonzero-offset imported substring(s) anywhere; some_j means any truthy joined j. Not established live targets.','losses':out,'detail':extra},sort_keys=True)+'\n');t.replace(p)
