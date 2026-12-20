from trees import *
import random,sys,itertools,gzip
national='gb ie nz ng ke de ar es ca jm sg bs pk bz gh zw ug zm na tt za mx sa pl ru fr ga br pt eg au'.split()
# Frozen independent of outcome; enrich for act-wide composition cues, not polarity or expected answer.
cue=re.compile(r'(?i)\b(?:qu[oó]rum|кворум\w*|نصاب|beschlussfähig\w*|age of|years of age|years old|lebensjahr\w*|edad|anos de idade|âge|возраст\w*|wieku|سن|unless|notwithstanding|subject to section|sauf|salvo|ressalvado|vorbehaltlich|chyba że|باستثناء|за исключением|provided that|meeting of|constituted|composição|integrada|se compone|composé|besteht aus|składa się|consists? of|members of the|means a person|retir\w* age|minimum age|compulsory retirement)\b')
def run(cc):
 x=next(x for x in plans() if x['unit']==cc);ls=[];ct=Counter();rng=random.Random(cc)
 for a in read(x,2,1400):
  if os.getloadavg()[0]>87.5:
   while os.getloadavg()[0]>87.5:time.sleep(10)
  ct['ok']+=1;w=sum(bool(cue.search(p['text'])) for p in a['pp']);ct['cue']+=w>=2
  if sum(len(p['text']) for p in a['pp'])>600000:continue
  ls.append((min(w,3)+rng.random(),a));
  if len(ls)>190:ls=sorted(ls,reverse=True)[:85]
 ls=sorted(ls,reverse=True)[:85];print(cc,ct,len(ls),flush=True)
 with gzip.open(f'study/{cc}.gz','wt',compresslevel=2) as out:
  for w,a in ls:out.write(json.dumps(a,ensure_ascii=False,default=str)+'\n')
def study():
 its=[]
 for cc in national:its.append(map(json.loads,gzip.open(f'study/{cc}.gz')))
 return list(itertools.islice((a for r in itertools.zip_longest(*its) for a in r if a),2000))
if __name__=='__main__':
 for cc in national:
  if not Path(f'study/{cc}.gz').exists():run(cc)
 print(Counter(a['cc'] for a in study()))
