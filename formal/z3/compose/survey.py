# Before fitting: count pairs of different provisions with candidate guards across corpora.
from trees import *
import sys,random
month='janu|janv|fev|fév|feb|mar|apri|abri|avr|may|mai|jun|jui|jul|ago|aug|aoû|sep|set|oct|okt|out|nov|dec|déce|dez|dic|ener|mär'
DATE=r'\b\d\d?(?:er|\.)?(?: de)? (?:'+month+r')\w*(?: de| del)? (?:19|20)\d\d\b'
START=r'(?:this (?:[a-z]+ )?(?:act|ordinance|order|regulation|decree) |cet(?:te)? loi |la présente (?:loi|ordonnance) |dies\w* (?:gesetz|verordnung) |(?:esta|la presente|a presente) (?:lei|ley) |(?:o|el) presente (?:decreto|diploma) ).{0,65}?(?:force|operation|effect|commence|vigueur|kraft|vigor)'
TIME=r'(?:no later than|not later than|no later|on or before|before|by|après|jusqu.au|avant|au plus tard|hasta|antes|a más tardar|a partir del|até|antes de|bis (?:zum|spätestens)|vor dem|nach dem|außer Kraft|spätestens)\b.{0,30}?'+DATE
A=r'(?:qu[oó]rum|кворум\w*|نصاب|beschlussfähig\w*|délib[ée]r\w+ valablement|valablement délib|pode reunir|constituci[oó]n v[aá]lida)'
B=r'(?:shall consist|consists of|compris\w+|compos[ét]\w+|sont membres|integrado|integrada|compuesto|besteht aus|setzt sich|é constituíd\w+|terá|será formad\w+)'
C=r'(?:casting vote|tie of votes|equality of votes|égalit[ée] des voix|prépond[ée]rant\w*|stimmengleichheit|voto de calidad|empate|voto de qualidade)'
D=r'(?:age of |years of age|âge de |edad de |anos de idade|lebensjahres?|haya cumplido|nie ukończy|возраст\w+)'
E=r'(?:a[n]?|the) ([a-z-]+(?: [a-z-]+)?) (?:shall|may|must) not\b'
F=r'(?:(?:subject to|notwithstanding|except as provided (?:for )?in) section \d+|abweichend von §|sous réserve de l.article \d|par dérogation à l.article \d|no obstante lo (?:previsto|establecido) en el artículo)'
G=r'\b(?:meeting|election|poll|elections|ballot|notice|nomination|voting|union)\b.{0,70}\b(?:days?|weeks?)\b|\b(?:days?|weeks?)\b.{0,55}(?:meeting|election|poll|notice|nomination|voting|union)\b'
H=r'\b(?:this Act (?:shall |does )?not apply|shall not apply to|does not apply to|is not applicable to|do not apply to|no se aplicar\w* a|ist nicht anzuwenden auf|gilt nicht für|ne s.applique pas|não se aplica)\b'
I=r'(?:means|includes|does not include|has the same meaning as|has the meaning (?:given|assigned)) (?:a |an |the |any )?\w+'
J=r'\b(?:directors|members|composition|committee|representatives|conseil|miembros|comité|membres|membros|mitglieder)\b'
V=r'(?:(?:two|three|one)[- ](?:thirds?|quarters?)|majority|majorité|mayor[ií]a|mehrheit|maioria) (?:of|der|de[sl]?)\b'
K=r'\b(?:not (?:less|more) than|at (?:least|most)|not (?:earlier|later) than)\b'
rx=[re.compile(s,re.I)for s in [START,TIME,A,B,C,D,E,F,G,H,I,J,V,K]]
pairs=['01','23','24','2c','55','66','77','88','99','aa','bb','bc','bd','dd']
def measure(task):
 done=set();out=open(f'scan/{task}','a');done={json.loads(s)[0]for s in Path(out.name).read_text().splitlines()}
 for j,x in enumerate(queue()):
  if j%4!=task or x['unit'] in done:continue
  z=Counter()
  try:
   for a in safe(x):
    z['acts']+=1;p=[re.sub(r'\s+',' ',v['text'])for v in a['pp']];z['pp']+=len(p)
    h=[{j for j,t in enumerate(p)if e.search(t)}for e in rx]
    for u,v in pairs:
     i,j=int(u,16),int(v,16)
     if h[i] and h[j] and len(h[i]|h[j])>1:z[u+v]+=1
  except Exception as e:print(x['unit'],type(e).__name__,flush=True);continue
  out.write(json.dumps([x['unit'],dict(z)])+'\n');out.flush()
def queue():
 keys={x[0] for x in json.loads(Path('inv.json').read_text())}-{'br-originais','us-sal','us-sal-split','gb-lex-primary','de-bgbl'}
 return sorted((x for x in plans() if x['unit']in keys and x['unit']==x['cc'] and x['cc']!='us'),key=lambda x:(x['unit']not in ['ke','gh','pl','de','gb','fr','nz','br','mx','sg','za','co','au','ie','es','pt','pk','ca','ru'],-x['bytes']))
# additional ex ante exclusions: titles that indicate decrees on individual cases
individual=re.compile(r'(?i)autorisant|portant (?:autorisation|inscription|promotion|attribution|nomination|affectation|admission|octroi|radiation)|nationalité|(?:acquisi|opç)[çc]|concessão|outorga|regist[ro]|utilidade pública|autoriz[ae]|تعيين|الترخيص|تجنس|منح|تخصيص|تصحيح اسم|declaraç|déclarant|homologa|rechtspers|ciudadan[ií]a|pensión|私|nombre de|a favor de|desígna|création de la société|\bname\b|investidura|pension|honorary|relief|for the (?:relief|benefit)|indemnity of|private|granting|confirmed|divorce|decease|estate of|divor[ct]|na[dt]ionalit|naturaliz|naturalis|passing of|expulsion|выдаче|награжд|przyznani|uhonorowan')
def safe(x):
 while os.getloadavg()[0]>=87.5:time.sleep(6)
 for a in read(x,2,2000):
  if os.getloadavg()[0]>=87.5:
   while os.getloadavg()[0]>=87.5:time.sleep(10)
  if individual.search(a['title']) or sum(len(p['text']) for p in a['pp'])>600000:continue
  yield a
if __name__=='__main__':measure(int(sys.argv[1]))
