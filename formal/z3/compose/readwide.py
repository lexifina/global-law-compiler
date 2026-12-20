from pathlib import Path
import gzip,json,random

def sets():
 for path in sorted(Path('wide/replay').glob('*.proof.gz')):
  for d in map(json.loads,gzip.open(path)):
   m=d['meta'];yield m['cc'],m['act_id'],d

def prep():
 folder=Path('review2');folder.mkdir(exist_ok=True);rand=random.Random(5817)
 cand=[];extra=[]
 for cc,aid,d in sets():
  if d['answers'][0]['question']['kind']=='cross':
   if len(d['answers'])>1:extra.append(d)
   continue
  cand.append(d)
 cand+=rand.sample(extra,3);rand.shuffle(cand)
 for j,d in enumerate(cand):
  if d["meta"]["cc"]=="dm":continue
  m=d['meta'];pieces=[];cited={}
  for a in d['atoms'].values():
   s=a['source'];c=s['clause'];t=s['words']
   if len(t)>len(cited.get(c,'')):cited[c]=t
  for c,t in sorted(cited.items()):
   if len(t)>6200:
    terms=[s for a in d['atoms'].values()if not a['issue'] and (s:=a['source'])['clause']==c]
    if terms:
     k=min(x['start']for x in terms);l=max(x['end']for x in terms)
     t='[...] '+t.encode()[max(k-1300,0):l+1300].decode(errors='ignore')+' [...]'
   pieces.append(c+'\n'+t)
  content='\n'.join([f'P{j+1:02} '+m['cc']+' '+m['title'],*pieces])+'\n'
  (folder/f'P{j+1:02}.txt').write_text(content)
  print(j+1,m['cc'],m['act_id'][:55],len(content))
if __name__=='__main__':prep()
