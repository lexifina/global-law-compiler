"""Post-freeze alignment on first frame only. Exclude exposed sample."""
from stage10 import *
import calendar

def pinpoint(x,d):
 s=d['content'];i,j=x['day'];u,v=x['whole'];a=d['start'];b=s.encode()
 def piece(l,r):
  n=len(s[:l].encode());m=len(s[:r].encode());return [a+n,a+m,H(b[n:m])]
 need(u<=i<j<=v and int(s[i:j])==int(x['value'][-2:]),'numeral')
 return dict(date=piece(u,v),day=piece(i,j),iso=x['value'])

def align(q,source,reading):
 d,e=q['doc'],q['second'];k=e['act_id'];f=raw(d);a=source['local'][f];b=source['eu'][k];meta=json.loads(b['content'])
 need(meta['celex']==k==q['law'] and a['cc']==d['cc'],'identity')
 local=a['content'].encode();eu=(k+' | '+meta['title']+'\nAdopted: '+meta['dates']['adopted']).encode()
 for w,rawb in [(d,local),(e,eu)]:need(w['start']==0 and w['end']==len(rawb) and w['sha']==H(rawb),'normalized replay')
 m=re.match(r'^(\d+)-(\d\d), one instrument; A local day at characters (\d+):(\d+), B register\.',q['scope']);need(m,'scope')
 y,n,x,z=map(int,m.groups());need(0<=x<z<=len(a['content']),'range')
 sel=[h for h in reading[f]if h['day']==[x,z]];target,=reading[k]
 row=dict(local=f,eu=k,normalized=[d['sha'],e['sha']],B=pinpoint(target,b),A=None)
 if len(sel)!=1:return row,'unknown'
 token,=sel;row['A']=pinpoint(token,a)
 ISO=f'{y}-{n:02}-';i,j=(int(t['value'][-2:])for t in [token,target]);high=calendar.monthrange(y,n)[1]
 ok=all(t['value'].startswith(ISO)for t in [token,target]) and q['domain']==[1,high] and q['rules']==dict(a=[[i,i]],b=[[j,j]],mode='either')
 return row,('sample' if f.endswith('701/noter.md')and k=='31992L0043'else 'agree')if ok else 'discordant'

def build():
 s=json.loads(Path('source10.json').read_bytes());dates=json.loads(Path('dates10.json').read_bytes());out=[];over=[]
 for ps,i,q,m in targets():
  if ps!=['waves/w11/formal/discover.locks.gz'] or not m:continue
  if raw(q['doc'])not in s['local']:
   out.append(dict(id=i,state='scope exclusion'));continue
  row,status=align(q,s,dates);out.append(row|dict(id=i,state=status))
  extra=['L014'] if status=='agree'else[]
  over.append(dict(id=i,clear=['L018']+extra,reason='national literal and EU register normalized anchors only'+('; dates separately transcribed on supplied frame' if extra else ''),evidence=['norm10.json','source10.json','dates10.json','NORM10.md'],two_readings=False,used=False,search=False))
 need(len(out)==63 and len(over)==62,'release')
 return out,over
if __name__=='__main__':
 out,over=build();print(collections.Counter(r['state']for r in out));save('norm10.json',out);save('overlay10.json',over)
