"""Own reader uses clause grammar; crosswalk to independently measured intervals.
Prior first reading CA-card.md; written after CA-copy, not a blind extraction by code."""
from ar_bind import sha,check,json,pathlib,sys
import re
D='cd459f0611c8d80074b0b18f21a01daafc59fe2deb5993854cc0db19eae67dd6'
S='0984cb5e94503876514aa7e96a3039dce203c57a238e32aeff102b16d325e5de'
def load():
 b=pathlib.Path('TCA39284-input').read_bytes();check(sha(b)==D,'CA');a=json.loads(b);u=a['raw']['39284'];s=u['source'];row,=[t for t in a['anchors']if t['ordinal']==39284]
 check(s['sha256']==row['text']==S==sha(u['text'].encode()) and s['provision']=='N-16.8#sec:3' and s['lang']=='en' and s['url']=='https://laws-lois.justice.gc.ca/eng/acts/N-16.8/','identity')
 check(u['version']=='strong/1' and not u['fields'] and sha(json.dumps(u,ensure_ascii=False,separators=(',',':')).encode())==row['packet'],'packet');return u
text=['The Minister of the Environment must prepare a report setting out the national strategy ', 'and cause the report to be laid before each House of Parliament ', 'on any of the first 15 days on which that House is sitting ', 'after the later of December 31, 2018, and the day that is two years after the day on which this Act receives royal assent.', 'The Minister must post the report on the departmental website ', 'within 10 days after the day on which the report is tabled in Parliament.']
def sites(n,t):
 e=0
 for role,s in zip('effect event period condition effect period'.split(),text,strict=True):
  check(t.count(s)==1 and t.index(s)>=e,role);j=t.index(s);e=j+len(s)
  l,k=(len(t[:x].encode())for x in (j,e));check(t.encode()[l:k].decode()==s,'offset');yield role,s,j,e,l,k

def bind():
 sys.path.insert(0,'../strong-core');import strong
 u=load();t=u['text'];b=pathlib.Path('CA-copy').read_bytes();check(sha(b)=='f3988e5e513d3a95866d0ded87af3d70da64a4909243964208c72ed240ac8ced','copy')
 q=[tuple(map(int,p)) for p in re.findall(r'\[(\d+),(\d+)\)',b.decode())];base=list(sites(1,t));check(q==[tuple(i[-2:])for i in base],'ranges')
 for role,s,j,e,l,k in base:strong.add(u,role,s,j,e,bytes=[l,k],sha256=sha(s.encode()),path='A')
 check(strong.validate(u),'strong');return {1:u}

def size():
 u=load();base=list(sites(1,u['text']));(x,)=re.findall(r'first (\d+) days',base[2][1]);(y,)=re.findall(r'within (\d+) days after',base[5][1]);return int(x),int(y)
def tests(out):
 refused=stable=0
 for n,u in out.items():
  t=u['text'];base=list(sites(n,t))
  for i,(role,s,*_)in enumerate(base):
   for v in (t.replace(s,''),t+s,t.replace(s,s[:-2]+'-')):
    try:list(sites(n,v))
    except ValueError:refused+=1
    else:raise ValueError('mutation survived')
   v=t.replace(s,'\tŹ'+s);z=list(sites(n,v));check([a[1] for a in z]==[a[1]for a in base]and z[i][4]==base[i][4]+3,'stable');stable+=1
 print('refused',refused,'stable',stable)
if __name__=='__main__':
 out=bind();tests(out);print(sum(len(u['fields'])for u in out.values()))
 f=pathlib.Path('ca-fields.new');f.write_text(json.dumps(out,ensure_ascii=False,indent=2,sort_keys=True));print(sha(f.read_bytes()));check(len(json.loads(f.read_text()))==1,'serialize');f.rename('ca-fields')
