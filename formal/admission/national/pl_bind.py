"""Historical arithmetic branch only. Positional semantic ledger, checksummed UTF-8."""
from ar_bind import sha,check,json,pathlib,sys
from copy import deepcopy
D='820ece3d88583edcee3d2ed2891c610de38d4d8f649dfbd06c47c40c86ed7ac9'
E='463b6b6f82adba7ab773848fc41f7e8e1e18685a4196c1c5ae52171cf980e653'
U='ustawa/1938/481'
anchors={50:[('scope','Liczba radnych wynosi w gminach wiejskich'),('population','do 5.000 mieszkańców - dwunastu'),('population','od 5.000 do 10.000 mieszkańców - szesnastu'),('population','powyżej 10.000 mieszkańców - dwudziestu')],
51:[('scope','wybierają w głosowaniu tajnym okręgowe kolegia wyborcze')],
53:[('scope','Gmina może stanowić jeden lub więcej okręgów wyborczych.'),('condition','W gminie, podzielonej na okręgi wyborcze, na jeden okręg nie może przypadać mniej niż 3 mandaty.')],
64:[('scope','art. 27 ust. (2) - 34.')],
65:[('population','Wyborca rozporządza tylu głosami, iluradnych wybiera kolegium wyborcze'),('exception','może jednak oddać swe głosy na mniejszą ilość kandydatów na radnych, rezygnując w ten sposób z pozostałych rozporządzalnych swych głosów.'),('condition','Na jednego kandydata wyborca może oddać tylko jeden głos.'),('effect','bez względu na to, na jakich listach nazwiska te są umieszczone.'),('scope','Przepis art. 36 ust. (3) stosuje się tu odpowiednio.')],
66:[('scope','stosuje się odpowiednio przepisy art. 37.')],
67:[('scope','Po zamknięciu głosowania komisja wyborcza ustali wynik wyborów.')],
68:[('population','ogólną ilość ważnych głosów, oddanych na kandydatów każdej listy'),('priority','dzieli się kolejno przez 1, 2, 3 itd.'),('condition','tyle kolejno największych liczb (ilorazów), ile mandatów jest do obsadzenia.'),('effect','przyznaje się tyle mandatów, ile liczb (ilorazów) przypada na nią'),('exception','2 lub więcej list, wykazujących jednakowe ilorazy końcowe, rozstrzyga los'),('priority','kolejna względna większość głosów ważnych, oddanych na kandydatów tej listy.'),('exception','W razie oddania jednakowej ilości głosów na 2 lub więcej kandydatów, o pierwszeństwie do uzyskania mandatu rozstrzyga los')],
69:[('condition','na podstawie przepisów art. 68 ust. (1) nie otrzymała ani jednego mandatu'),('condition','ilość głosów, oddanych na któregokolwiek kandydata takiej listy, przekracza połowę wspólnego ilorazu wyborczego dla całego okręgu'),('effect','przypadający innej liście, lecz nieobsadzony w myśl przepisów art. 68.'),('exception','Jeżeli jednak wszystkie mandaty w myśl przepisów art. 68 zostaną obsadzone'),('effect','otrzymuje mandat zamiast kandydata, uzyskującego z innej listy mniejszą ilość głosów i przy tym najmniejszą spośród kandydatów innych list, którzy mają prawo do mandatu w ostatniej kolejności według przepisów art. 68 ust. (2).'),('priority','jednakowym warunkom, uzasadniającym utratę mandatu'),('priority','o utracie mandatu rozstrzyga los'),('population','Wspólny iloraz wyborczy dla całego okręgu uzyskuje się przez podzielenie ogólnej sumy ważnych głosów, oddanych na kandydatów wszystkich list, przez liczbę przypadających na okręg mandatów.'),('scope','Na zastępców radnych będą wybrani ci kandydaci z listy')],
70:[('exception','Jeżeli zgłoszona zostanie tylko jedna lista kandydatów, głosowanie nie odbędzie się')]}

def load():
 def verified(file,pin):
  b=pathlib.Path(file).read_bytes();check(sha(b)==pin,'source');return json.loads(b)
 a,b=verified('PL-input',D),verified('PL-more',E)
 def packets():
  for row in a['anchors']:
   i=row['ordinal'];yield i,a['raw'][str(i)],row['packet']
  for row in b.values():yield row['ordinal'],row['packet'],row['digest']
 out={}
 for ordinal,u,digest in packets():
  s=u['source'];n=int(s['provision'].split(':')[-1]);check(s['provision']==U+'#art:'+str(n) and n not in out,'provision')
  check(ordinal==74499+n and s['act']==U and s['url']=='https://eli.gov.pl/api/acts/DU/1938/481' and u['version']=='strong/1','identity')
  check(sha(u['text'].encode())==s['sha256'] and sha(json.dumps(u,ensure_ascii=False,separators=(',',':')).encode())==digest,'hash');out[n]=u
 check(out.keys()==anchors.keys(),'domain');return out
def sites(n,t):
 e=0
 for role,s in anchors[n]:
  check(t.count(s)==1 and t.index(s)>=e,str((n,role)));j=t.index(s);e=j+len(s)
  i=len(t[:j].encode());k=len(t[:e].encode());check(t.encode()[i:k].decode()==s,'span')
  yield role,s,j,e,i,k

def bind():
 sys.path.insert(0,'../strong-core');import strong
 out=load()
 for n in sorted(out):
  u=out[n]
  for role,s,l,r,b,e in sites(n,u['text']):strong.add(u,role,s,l,r,bytes=[b,e],sha256=sha(s.encode()),path='exploratory')
  check(strong.validate(u),'strong')
 return out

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
 f=pathlib.Path('pl-fields.new');f.write_text(json.dumps(out,ensure_ascii=False,indent=2,sort_keys=True));print(sha(f.read_bytes()));check(len(json.loads(f.read_text()))==10,'serialize');f.rename('pl-fields')
