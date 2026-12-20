# Line labels in many scripts and number systems; returns common.Item objects.
import re
from collections import defaultdict
from sibling import Item
ROM='i ii iii iv v vi vii viii ix x xi xii xiii xiv xv xvi xvii xviii xix xx xxi xxii xxiii xxiv xxv xxvi xxvii xxviii xxix xxx'.split()
def S(s):return s.split()
# Letter orders; several per script where drafting habits differ. Per list the order with most +1 steps is used.
ALPHA={
 'lat':[S('a b c d e f g h i j k l m n o p q r s t u v w x y z'),S('a b c d e f g h i k l m n o p q r s t u v w x y z')],
 'cyr':[S('а б в г д е ж з и к л м н о п р с т у ф х ц ч ш щ э ю я'),S('а б в г д е ё ж з и й к л м н о п р с т у ф х ц ч ш щ ъ ы ь э ю я'),
        S('а б в г д ђ е ж з и ј к л љ м н њ о п р с т ћ у ф х ц ч џ ш'),S('а б в г д ѓ е ж з ѕ и ј к л љ м н њ о п р с т ќ у ф х ц ч џ ш'),
        S('а б в г ґ д е є ж з и і ї й к л м н о п р с т у ф х ц ч ш щ ю я'),S('а б в г д е ж з и й к л м н о п р с т у ф х ц ч ш щ ъ ю я'),
        S('а б в г ғ д е ё ж з и й к қ л м н о п р с т у ӯ ф х ҳ ч ҷ ш ъ э ю я'),S('а б в г д е ж з и к л м н о п р с т у ү ф х ц ч ш э ю я'),
        S('а б в г д е ё ж з и й к л м н о ө п р с т у ү ф х ц ч ш щ ъ ы ь э ю я')],
 'grk':[S('α β γ δ ε στ ζ η θ ι ια ιβ ιγ ιδ ιε ιστ ιζ ιη ιθ κ κα κβ κγ κδ κε'),S('α β γ δ ε ζ η θ ι κ λ μ ν ξ ο π ρ σ τ υ φ χ ψ ω')],
 'ara':[S('أ ب ج د ه و ز ح ط ي ك ل م ن س ع ف ص ق ر ش ت ث خ ذ ض ظ غ'),S('أ ب ت ث ج ح خ د ذ ر ز س ش ص ض ط ظ ع غ ف ق ك ل م ن ه و ي')],
 'heb':[S('א ב ג ד ה ו ז ח ט י יא יב יג יד טו טז יז יח יט כ')],
 'kor':[S('가 나 다 라 마 바 사 아 자 차 카 타 파 하 거 너 더 러 머 버 서 어 저 처 커 터 퍼 허')],
 'kana':[S('イ ロ ハ ニ ホ ヘ ト チ リ ヌ ル ヲ ワ カ ヨ タ レ ソ ツ ネ ナ ラ ム ウ'),S('ア イ ウ エ オ カ キ ク ケ コ サ シ ス セ ソ タ チ ツ テ ト ナ ニ ヌ ネ ノ')],
 'thai':[S('ก ข ค ง จ ฉ ช ซ ฌ ญ ฎ ฏ ฐ ฑ ฒ ณ ด ต ถ ท ธ น บ ป ผ ฝ พ ฟ ภ ม ย ร ล ว ศ ษ ส ห ฬ อ ฮ'),S('ก ข ฃ ค ฅ ฆ ง จ ฉ ช ซ ฌ ญ ฎ ฏ ฐ ฑ ฒ ณ ด ต ถ ท ธ น บ ป ผ ฝ พ ฟ ภ ม ย ร ล ว ศ ษ ส ห ฬ อ ฮ')],
 'deva':[S('क ख ग घ ङ च छ ज झ ञ ट ठ ड ढ ण त थ द ध न प फ ब भ म य र ल व श ष स ह'),S('क ख ग घ च छ ज झ ट ठ ड ढ त थ द ध न प फ ब भ म य र ल व श ष स ह')],
 'beng':[S('ক খ গ ঘ ঙ চ ছ জ ঝ ঞ ট ঠ ড ঢ ণ ত থ দ ধ ন প ফ ব ভ ম য র ল শ ষ স হ'),S('ক খ গ ঘ চ ছ জ ঝ ট ঠ ড ঢ ত থ দ ধ ন প ফ ব ভ ম য র ল শ ষ স হ')],
 'eth':[S('ሀ ለ ሐ መ ሠ ረ ሰ ሸ ቀ በ ቨ ተ ቸ ኀ ነ ኘ አ ከ ኸ ወ ዐ ዘ ዠ የ ደ ጀ ገ ጠ ጨ ጰ ጸ ፀ ፈ ፐ'),S('ሀ ለ ሐ መ ሠ ረ ሰ ቀ በ ተ ኀ ነ አ ከ ወ ዐ ዘ የ ደ ገ ጠ ጰ ጸ ፀ ፈ ፐ')],
 'geo':[S('ა ბ გ დ ე ვ ზ თ ი კ ლ მ ნ ო პ ჟ რ ს ტ უ ფ ქ ღ ყ შ ჩ ც ძ წ ჭ ხ ჯ ჰ'),S('ა ბ გ დ ე ვ ზ ჱ თ ი კ ლ მ ნ ჲ ო პ ჟ რ ს ტ ჳ უ ფ ქ ღ ყ შ ჩ ც ძ წ ჭ ხ ჴ ჯ ჰ')],
 'arm':[S('ա բ գ դ ե զ է ը թ ժ ի լ խ ծ կ հ ձ ղ ճ մ յ ն շ ո չ պ ջ ռ ս վ տ ր ց ւ փ ք օ ֆ')],
 'sinh':[S('අ ආ ඇ ඈ ඉ ඊ උ ඌ එ ඒ ඔ ඕ'),S('ක ඛ ග ඝ ච ඡ ජ ඣ ට ඨ ඩ ඪ ණ ත ථ ද ධ න ප ඵ බ භ ම ය ර ල ව ශ ෂ ස හ ළ')],
 'taml':[S('அ ஆ இ ஈ உ ஊ எ ஏ ஐ ஒ ஓ ஔ'),S('க ங ச ஞ ட ண த ந ப ம ய ர ல வ ழ ள ற ன')],
 'mya':[S('က ခ ဂ ဃ င စ ဆ ဇ ဈ ည ဋ ဌ ဍ ဎ ဏ တ ထ ဒ ဓ န ပ ဖ ဗ ဘ မ ယ ရ လ ဝ သ ဟ ဠ အ')],
 'khm':[S('ក ខ គ ឃ ង ច ឆ ជ ឈ ញ ដ ឋ ឌ ឍ ណ ត ថ ទ ធ ន ប ផ ព ភ ម យ រ ល វ ស ហ ឡ អ')],
 'lao':[S('ກ ຂ ຄ ງ ຈ ສ ຊ ຍ ດ ຕ ຖ ທ ນ ບ ປ ຜ ຝ ພ ຟ ມ ຢ ຣ ລ ວ ຫ ອ ຮ')],
}
SCRIPT=[('lat','a-zA-Z'),('cyr','а-яёђјљњћџѓѕќґєіїғқҳҷӯүөА-ЯЁ'),('grk','α-ωϛά-ώΑ-Ω'),('ara','\u0621-\u064a\u0647\u0640'),('heb','\u05d0-\u05ea'),
 ('kor','\uac00-\ud7a3'),('kana','\u30a2-\u30f3'),('thai','\u0e01-\u0e2e'),('deva','\u0915-\u0939'),('beng','\u0995-\u09b9'),('eth','\u1200-\u135a'),('geo','\u10d0-\u10f5'),('arm','\u0561-\u0586'),('sinh','\u0d85-\u0dc6'),('taml','\u0b85-\u0bb9'),('mya','\u1000-\u1021'),('khm','\u1780-\u17a2'),('lao','\u0e81-\u0eae')]
DIG={'0123456789':'ascii','٠١٢٣٤٥٦٧٨٩':'arab','۰۱۲۳۴۵۶۷۸۹':'pers','०१२३४५६७८९':'deva','০১২৩৪৫৬৭৮৯':'beng','๐๑๒๓๔๕๖๗๘๙':'thai',
     '០១២៣៤៥៦៧៨៩':'khm','໐໑໒໓໔໕໖໗໘໙':'lao','၀၁၂၃၄၅၆၇၈၉':'mya','０１２３４５６７８９':'full','༠༡༢༣༤༥༦༧༨༩':'tib'}
DMAP={c:(i,s) for ds,s in DIG.items() for i,c in enumerate(ds)}
CJK=dict(zip('〇一二三四五六七八九',range(10)))
def cjk(s):
 if s in('',):return 0
 n=0;cur=0
 for c in s:
  if c in CJK:cur=CJK[c]
  elif c=='十':n+=(cur or 1)*10;cur=0
  elif c=='百':n+=(cur or 1)*100;cur=0
  else:return 0
 return n+cur
ETH=dict(zip('፩፪፫፬፭፮፯፰፱',range(1,10)));ETH10=dict(zip('፲፳፴፵፶፷፸፹፺',range(10,100,10)))
def eth(s):
 n=0
 for c in s:
  if c in ETH:n+=ETH[c]
  elif c in ETH10:n+=ETH10[c]
  elif c=='፻':n=(n or 1)*100
  else:return 0
 return n
CIRC={chr(0x2460+i):i+1 for i in range(20)}|{chr(0x3251+i):21+i for i in range(15)}
SUF='bis ter quater quinquies sexies septies octies novies nonies decies'.split()
ORDW={'ara':S('أولا ثانيا ثالثا رابعا خامسا سادسا سابعا ثامنا تاسعا عاشرا')}
def norm(t):
 t=t.lower().replace('ϛ','στ').replace('ά','α').replace('έ','ε')
 return t.translate(str.maketrans('إآاٱةى','أأأأهي'))
L1='a-zA-Zа-яёђјљњћџѓѕќґєіїғқҳҷӯүөА-ЯЁα-ωϛΑ-Ω\u0621-\u064a\u05d0-\u05ea\uac00-\ud7a3\u30a2-\u30f3\u0e01-\u0e2e\u0915-\u0939\u0995-\u09b9\u1200-\u135a\u10d0-\u10f5\u0561-\u0586\u0d85-\u0dc6\u0b85-\u0bb9\u1000-\u1021\u1780-\u17a2\u0e81-\u0eae'
DG='0-9٠-٩۰-۹०-९০-৯๐-๙០-៩໐-໙၀-၉０-９'
TOK=(r'(?P<d>['+DG+r']{1,3})(?P<s>(?:[ \u00a0]?(?:'+'|'.join(SUF)+r')\b|(?<=[0-9])[a-z](?=[\).])|[ \u00a0]?مكرر(?:\s?\(?\w*\)?)?))?'
 r'|(?P<o>'+'|'.join(ORDW['ara'])+r')ً?'
 r'|(?P<f>الف)'
 r'|(?P<c>[〇一二三四五六七八九十百]{1,4})'
 r'|(?P<e>[፩-፼]{1,3})'
 r'|(?P<q>[①-⑳㉑-㉟])'
 r'|(?P<r>(?:[ivxIVX]{1,6}))(?=[ \u00a0]?[\).:—–-])'
 r'|(?P<l>(?:στ|ι[α-θ]|κ[α-ε]|י[א-ט]|ט[וז])|['+L1+r'])')
RX=re.compile(r'(?m)^[ \t\u00a0\u3000>*#]*(?:\*\*)?(?:\d{1,4}\.?[ \t]+(?=[\(（]))?(?P<b>[\(（\[][ \u00a0]?)?(?:'+TOK+r')(?P<k>[ \u00a0]?(?:[΄ʹ\']?[\)）\]]|[.．:፡、]|[ \u00a0]?[—–-](?!\w)|(?<=[\)）])))?(?P<z>\u3000|(?<=[、）\)])|(?=[ \t\u00a0]|$))')
def classify(m):
 g=m.groupdict();b=g['b'] or '';k=(g['k'] or '').strip();close=k[-1:] if k else ''
 if b and close not in ')）]':return None
 if g['c']:
  if not(close=='、' or b and close in '）)' or (g['z'] or '')=='\u3000'):return None
  n=cjk(g['c']);return ('cjk',n,g['c']) if 0<n<=300 else None
 if g['q']:return ('circ',CIRC[g['q']],g['q'])
 if g['e']:
  n=eth(g['e']);return ('eth',n,g['e']) if n else None
 if not close and (g['z'] or '')!='\u3000' and not g['q']:return None
 if g['d']:
  ds=g['d'];sysn={DMAP[c][1] for c in ds}
  if len(sysn)>1:return None
  n=int(''.join(str(DMAP[c][0]) for c in ds));sfx=(g['s'] or '').strip()
  if not 0<n<=300:return None
  return ('d'+sysn.pop()+('+' if sfx else ''),n,ds+sfx)
 if g['o']:return ('ordw',ORDW['ara'].index(g['o'])+1,g['o'])
 if g['f']:return ('l:ara','أ',g['f'])
 if g['r']:
  x=g['r']
  if x.lower() not in ROM:return None
  if len(x)==1:return ('?'+('U' if x.isupper() else 'l'),x,x)
  return ('r'+('U' if x.isupper() else 'l'),ROM.index(x.lower())+1,x)
 x=g['l']
 sc=next((s for s,rg in SCRIPT if re.fullmatch('['+rg+']+',x)),None)
 if not sc:return None
 case='U' if x[:1].isupper() and x[:1]!=x[:1].lower() else 'l'
 return ('l:'+sc+case,norm(x),x)
def parse(t,lang=None):
 raw=[]
 for m in RX.finditer(t):
  c=classify(m)
  if not c:continue
  kind,n,tok=c;br=(m.group('b') or '').strip();k=(m.group('k') or '').strip()
  style=kind+'|'+br+'|'+k[-1:]
  st=m.start('d') if m.group('d') else next(m.start(x) for x in 'ofceqrl' if m.group(x) is not None)
  raw.append([m.start(),st,st+len(tok),n,style,tok,m.end()])
 # Letters: choose per style the alphabet with most +1 steps.
 by=defaultdict(list)
 for r in raw:
  if r[4].startswith('l:'):by[r[4]].append(r)
 for st,g in by.items():
  sc=st[2:].split('|')[0].rstrip('Ul')
  best=None
  for al in ALPHA.get(sc,[]):
   pos={x:i+1 for i,x in enumerate(al)}
   v=[pos.get(r[3],0) for r in g];sc1=sum(1 for a,b in zip(v,v[1:]) if b==a+1 and a)-sum(1 for x in v if not x)
   if best is None or sc1>best[0]:best=(sc1,v)
  for r,x in zip(g,best[1] if best else [0]*len(g)):r[3]=x
 # Single i/v/x: letter if a same-format letter just before is h/u/w, else roman when a roman list of the format exists.
 out=[]
 for j,r in enumerate(raw):
  if r[4].startswith('?'):
   case=r[4][1];rest=r[4][2:];tok=r[5].lower();prevl=[q for q in raw[:j] if q[4]=='l:lat'+case+rest]
   romn=[q for q in raw[:j] if q[4]=='r'+case+rest]
   letter=prevl and prevl[-1][5].lower()=={'i':'h','v':'u','x':'w'}[tok] or not romn and not tok=='i'
   if tok=='i' and not prevl:letter=False
   if letter:r[4]='l:lat'+case+rest;r[3]=ALPHA['lat'][0].index(tok)+1
   else:r[4]='r'+case+rest;r[3]=ROM.index(tok)+1
  if isinstance(r[3],int) and 0<r[3]<=300:out.append(r)
 items=[]
 for j,r in enumerate(out):
  a=r[0];line=t[t.rfind('\n',0,a)+1:r[1]]
  items.append(Item(j,r[1],r[2],r[3],r[4],len(line.expandtabs())-len(line.lstrip(' \t\u00a0\u3000')),r[5]))
 for j,it in enumerate(items):
  end=out[j+1][0] if j+1<len(out) else len(t);it.text=t[out[j][6]:end].strip()
 return items
