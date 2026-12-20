from bulk import *
from sample import study
def audit(path='v1/sample'):
 rows=[]
 for y in map(json.loads,gzip.open(path+'.proof.gz')):
  for n,z in enumerate(y['answers']):
   rs=[y['rules'][k] for k in z['question']['rules']]
   rows.append((y['meta'],n,z['question']['kind'],rs))
 return random.Random(16122026).sample(rows,150)
def make():
 acts={(a['unit'],a['act_id']):{p['prov_id']:p['text'].encode() for p in a['pp']} for a in study()}
 with open('v1/audit.tsv','w') as out,open('ac','w') as sn:
  for i,(a,n,k,rs) in enumerate(audit(),1):
   sub=rs[0]['subject'];parts=[];loc=[]
   for j,r in enumerate(rs):
    src=r['source'];c=src['clause'];t=acts[a['unit'],a['act_id']][c];l,h=src['start'],src['end'];loc.append(c+':'+str(l))
    def short(t):return norm(t.decode(errors='ignore')).replace(sub,'_')
    parts.append(short(t[max(l-(34 if j==0 or k!='definition' else 4),0):l])+'['+short(t[l:h])[:58]+']'+short(t[h:h+22]))
   print(i,a['unit'],a['act_id'],n,k,sub,*loc,sep='\t',file=out)
   print(i,a['cc'],sub,' / '.join(parts),file=sn)
if __name__=='__main__':make()
# Manual assessments 16 Dec. Unit: does the entire join in this question
# look like the same referent with that qualifier on it at the same stage?
# Not correctness of the predicate, definition expansion or full guard.
manual={
 'scope:multiple or foreign enactments/parts':'1 10 17 36 37 46 52 55 60 65 72 81 90 91 96 97 99 100 107 109 111 114 115 119 121 122 124 127 129 131 140 148',
 'scope:section only':'136',
 'scope:deleted wording':'7',
 'scope:different named committees':'83 146',
 'head:producer':'5 145 150','head:information':'6 57 86 98','head:loan':'14',
 'head:national':'19','head:member':'22 25 44 62 80 143','head:report':'23',
 'head:director':'24','head:transfer order':'27 53','head:party':'31','head:system':'33',
 'head:agreement':'51 68','head:user':'56','head:correspondence':'59',
 'head:proceedings':'77','head:repairs':'78','head:land':'137',
 'role:law enforcement vs corporate':'16','role:membership of council vs profession':'73',
 'stage:orders vs interim certificate':'9','stage:payment after defining age':'128',
 'uncertain:generic or different term':'29 75','uncertain:multiple meanings':'64 130','uncertain:modifier':'103',
}
def labels():
 marks={int(i):k for k,v in manual.items() for i in v.split()};assert len(marks)==sum(len(v.split()) for v in manual.values())
 out=[marks.get(i,'plausible') for i in range(1,151)];print(Counter(k.split(':')[0] for k in out))
 Path('v1/binding.tsv').write_text(''.join(str(i)+'\t'+v+'\n' for i,v in enumerate(out,1)))
if __name__=='__main__':labels()
