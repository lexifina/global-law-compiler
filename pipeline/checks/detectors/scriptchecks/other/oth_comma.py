import regex as r
patterns={}
for l,s in [('bn','Bengali'),('lo','Lao')]:
 atom=fr'[\p{{Script={s}}}&&[\p{{L}}\p{{M}}]]'
 elem=fr'{atom}{{3,32}}'
 patterns[l]=r.compile(fr'(?V1){atom}, {elem}(?P<mark>,,) {elem}, {atom}')
def matches(t,l):
 if l in patterns:
  for m in patterns[l].finditer(t):yield m.span('mark')
if __name__=='__main__':
 import json
 stats={}
 for l,t in [('bn','সম্পদ, অধিকার,, ক্ষমতা, কর্তৃত্ব'),('lo','ສັນຍາ, ຄຸນນະພາບຂອງວຽກ,, ເຕັກນິກ, ການ')]:
  assert list(matches(t,l))==[(t.index(',,'),t.index(',,')+2)]
  neg=[t.replace(',,',x) for x in [',',', ,',',,,',';,','\n,,']]+[t.split(', ',1)[-1],t.replace(',,', '12,,')]
  assert not any(list(matches(x,l)) for x in neg)
  stats[l]=[1,len(neg)]
 print(json.dumps(stats))
