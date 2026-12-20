from gather import held
import re
for i,a,d in held():
 print(i,a['cc'],end=' ')
 for x in d['rules'].values():
  s=x['source'];t=next(p['text'] for p in a['pp'] if p['prov_id']==s['clause']);
  if 'cast' in x['action']:
   print('~',end='');continue
  txt=t.encode()[s['start']:s['end']+70].decode(errors='replace').replace('\n',' ');w=s['words'].replace('\n',' ')
  ls=list(re.finditer(r'\([a-z]\) ',w))
  txt=w[:ls[0].start()]+''.join(re.split(' +',w[l.start()+4:])[0]+','for l in ls) if len(ls)>0 and x['frame']=='meeting' else txt[:len(w)+24] if x['frame']=='meeting' else txt[:145]
  print(s['clause'].split('#')[-1],txt,end=' | ')
 print()
