"""Logic probes. Offsets refer to unchanged Unicode. A correction is evidence of
an earlier reading, NOT an allegation against the corrected statute. No I/O.
All windows fixed; never compare every sentence with every other sentence.
"""
import re
from collections import Counter
VERSION='1.1'
CHECKS={}
def reg(k,n,l,g):
    CHECKS[k]={'name':n,'langs':l.split(),'gate':g}
JA='ja'
reg('nd-01','Version and short name disagree',JA,r'改正[後前]の')
reg('nd-02','Counting unit',JA+' en',r'属する日|月の翌日の初日|月の属する月|日から翌日|(?i:last day of the day)')
reg('nd-03','Night window',JA,r'午後(?:10|１０|十)時')
old=re.compile(r'改正([前後])の(?:(?!改正[前後]の)[^\n（）()。「」]){1,82}?(?:条例|規則|規程|要綱|法律|訓令|政令|細則)\s{0,3}[（(]以下[、,\s]{0,3}「改正([前後])の[^「」]{1,45}」という')
unit=re.compile(r'日[のが]属する日の(?:翌月|初日|末日|翌々月)|月の翌日の初日|月の属する月の(?:初日|末日|翌月)|(?:[4４四]月[1１一]日から翌日の?[3３三]月(?:31|３１|三十一)日|(?:12|１２|十二)月(?:29|２９|二十九)日から翌日の?[1１一]月[3３三]日)')
month=re.compile(r'\blast day of the day (?:fixed|appointed|specified|prescribed)\b',re.I)
night=re.compile(r'午後(?:10|１０|十)時から翌日の?午後[5５五]時')
# Printed old/new pairs in correction notices, NOT inferred amendment pairs.
P='na-01 na-02 na-03 na-10'.split()
G=r'(?i)au lieu de|onde se l|onde diz|donde dice|on diu|invece di|anzich[ée]|should read|incorrectly|zu streichen|statt .{1,22} muss'
for k,n in zip(P,['Limit reversed','Negative changed','Joining word changed','Exchanged values']):
    reg(k,n,'fr pt es ca en it'+(' de' if k=='na-02' else ''),G)
a1=r'au lieu de|onde se l[êe]|onde diz|donde dice|on diu|invece di|anzich[ée]|(?:reads?|instead of)\s{0,4}[:“"‘]'
a2=r'\b(?:il (?:convient de|faut) lire|lire|deve [ls]er[- ]se|deve ler|dever[áa] ler[- ]se|deve dizer|dever[áa] dizer|debe decir|ha de dir|s.hi ha de llegir|leggasi|leggi|(?:it )?should read)\b'
opening=re.compile(r'\b(?:'+a1+r')\b|\b(?:reads?|instead of)\s{0,4}[:“"‘]',re.I)
change=re.compile(a2,re.I)
close=re.compile(r'(?:(?<![º°])\.[ \t]{0,3}(?:\n|$)|[»”"]\s{0,4}[.;]|[;\n]\s{0,4}(?=\d{1,3}[).]))')
word=re.compile(r'\d{1,12}(?:[.,]\d{1,7})?|[^\W\d_]{1,60}')
flip={}
for s in ['inferior superior','mínimo máximo','mínima máxima','minimum maximum','moins plus','menor maior','menor mayor','antes depois','avant après','antes después','inférieur supérieur','inférieure supérieure','més menys','mínim màxim','après avant','lower higher','more less','before after','atleast atmost','minimo massimo','prima dopo']:
    a,b=s.split();flip[a]=b;flip[b]=a
link={'ou':'e','o':'y','or':'and','i':'o','et':'ou','e':'o'}
pairs={frozenset(x) for x in link.items()}
neg={'ne','n','pas','non','não','no','not','nicht'}
# Disjoint pair windows. Trim shared ends then distinguish semantic substitutions.
def diff(l,r):
    a=b=0
    while a<min(len(l),len(r)) and l[a]==r[a]: a+=1
    while b<min(len(l),len(r))-a and l[-1-b]==r[-1-b]: b+=1
    x,y=l[a:len(l)-b],r[a:len(r)-b]
    if len(x)==len(y)==1:
        if flip.get(x[0])==y[0]: return P[0]
        if frozenset((x[0],y[0])) in pairs and (a+b or x[0] not in ('i','e','o','y')): return P[2]
    if (x or y) and len(x)+len(y)<=12 and (not x or not y or a+b) and Counter(t for t in x if t in neg)!=Counter(t for t in y if t in neg):
        if [t for t in x if t not in neg]==[t for t in y if t not in neg]:return P[1]
    if len(x)==len(y) and len(x)>=2 and x[0][0].isdigit() and x[-1][0].isdigit() and x[0]==y[-1]!=y[0]==x[-1] and x[1:-1]==y[1:-1]:return P[3]
special=[('na-02',re.compile(r'\b(?:Wort|Wortlaut)\s{1,4}[„"»]nicht[“"«] zu streichen\b',re.I)),('na-03',re.compile(r"[‘'“\"](and|or)[’'”\"] was used incorrectly(?: twice)? instead of [‘'“\"](and|or)[’'”\"]",re.I))]
def notices(t,en):
    for k,rx in special:
        if k in en:
            for m in rx.finditer(t):
                if not m.groups() or m[1].lower()!=m[2].lower(): yield k,*m.span(),91,'explicit historical correction instruction'
    end=0
    for m in opening.finditer(t):
        if m.start()<end:continue
        u=change.search(t,m.end(),m.end()+660)
        if not u or opening.search(t,m.end(),u.start()):continue
        z=min(len(t),u.end()+670)
        for rx in (opening,close):
            f=rx.search(t,u.end(),z)
            if f:z=f.start()
        end=z
        x=[q.group().lower() for q in word.finditer(t,m.end(),u.start())]
        y=[q.group().lower() for q in word.finditer(t,u.end(),z)]
        # Never accept a partial match by trimming to the left phrase length.
        k=diff(x,y)
        if k and k in en and x and y:yield k,m.start(),z,90,'old and new readings in a correction; historical only'
reg('board','Quorum above size','en fr es pt',r'(?i)qu[oó]rum')
reg('penalty','Inverted sentencing range','en fr es pt it de ro ru',r'(?i)imprison|prison|prisi[oó]n|pris[aã]o|reclus|deten[zç]|freiheitsstrafe|închisoare|лишени[ея] свободы')
reg('gaps','Unassigned boundary','en fr es ca pt ru',r'(?i)more than|over [0-9]|plus de|m[aáé]s de|mais de|свыше|более')
reg('impossible','Infeasible interval','en fr es pt',r'(?i)less than|at most|younger than|moins de|men[ou]s de')
reg('exception','Guard exhausted','en fr es',r'(?i)unless |except |sauf |salvo ')
reg('contradictions','Opposite instructions','en',r'(?i)(?:must|shall) not ')
reg('circles','Closed definition','en fr es pt',r'(?i)means |signifie |significa |entende-se por ')
nums='one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty'.split()
num=r'(?:[0-9]{1,3}|'+r'|'.join(nums)+r')'
def nval(x):return int(x) if x.isdigit() else 1+nums.index(x.lower())
size=re.compile(r'\b(?:shall (?:consist of|comprise|be composed of)|consists of|comprised of|compos[ée]e? de|compuest[oa] (?:de|por)|compost[oa] (?:de|por)) ('+num+r') (?:members|membres|miembros|membros)\b',re.I)
quorum=re.compile(r'\bqu[oó]rum (?:of |for (?:a |any )?meeting(?:s)? )?(?:(?:shall be|is|est de|es de|será de|é de) )?(?:at least )?('+num+r')\b(?![%/0-9]|[.,]\d| (?:per|por|pour|percent|in|out)\b)',re.I)
pen=r'(?:imprisonment|emprisonnement|prison|prisión|prisão|reclus(?:ión|ão|ione)|detenção|freiheitsstrafe|închisoare|лишения свободы)'
year=r'(?:years?|months?|days?|ans?|mois|jours?|años?|meses|días?|anos?|dias?|anni|mesi|jahren?|monaten?|ani|luni|лет|года|месяцев)'
prison=re.compile(pen+r' (?:for (?:a term of )?|de |d[e’\']|von |da |от |la )?(?:not less than |at least |au moins |from |entre |de |от )?(\d{1,3})(?: ('+year+r'))? (?:to|(?:and |but )(?:not more than|not exceeding)|à|a|até|bis(?: zu)?|la|до|y|e|et) (\d{1,3}) ('+year+r')\b',re.I)
amend=re.compile(r'\b(?:substitut|replac|chang|amend|redu[cz]|remplac|modifi|sustitu|substitu|pass[ea]|alterad|supprim|aument|instead|decrease|increas|lowered|raised|convert|замен|ersetz|înlocui)',re.I)
below=r'less than|under|fewer than|moins de|menos de|menys de|менее|меньше'
above=r'more than|over|plus de|más de|més de|mais de|свыше|более'
axis=r'(?:employees|workers|members|persons|inhabitants|voters|residents|habitants|salariés|habitantes|trabajadores|assalariats|treballadors|empregados|человек[а]?|граждан)'
lo=re.compile(r'\b(?:('+below+r') |(\d{1,7}) (?:to|à|a|até|до) )(\d{1,7}) ('+axis+r')\b',re.I)
hi=re.compile(r'\b(?:'+above+r') (\d{1,7}) ('+axis+r')\b',re.I)
# Strict comparisons on the same discrete bound. No inference between hours and days.
lim=r'(?:years|months|days|ans|mois|jours|años|meses|días|anos|dias)'
interval=re.compile(r'\b(at least|more than|over|older than|au moins|plus de|al menos|más de|pelo menos|mais de) (\d{1,5})(?: ('+lim+r'))? (?:and|but|et|mais|y|pero|e|mas) (less than|at most|younger than|moins de|menos de) (\d{1,5}) ('+lim+r')\b',re.I)
quant=r'(?:at least|no fewer than|au moins|al menos)'
exclude=re.compile(r'\b(?:if|when|si) ([\w ]{3,55}?) '+quant+r' (\d{1,6}) ([a-zÀ-ž]{3,22})[,;.]? [^.!?;]{0,125}?\b(?:unless|except (?:if|when)|sauf si|salvo si) \1 '+quant+r' (\d{1,6}) \3\b(?=\s{0,3}[.;]|$)',re.I)
# Full sentences, repeated explicit actor and verb phrase, no qualification.
duty=re.compile(r'(?:^|[.?!;]\s{1,4}|\b\d{1,3}[)]\s{1,4})((?:the|a|an|each|every) [a-z -]{3,48}?) (shall|must) (not )?([a-z][a-z -]{7,86})(?=[.;]|$)',re.I)
qual=re.compile(r'\b(?:subject|only|unless|if|where|when|otherwise|except|until|before|after|despite|or|without|either)\b',re.I)
term=r'[a-zÀ-ž][a-zÀ-ž -]{1,55}'
definition=re.compile(r'[“‘«"\']('+term+r')[”’»"\'] (?:means|signifie|significa) (?:the |le |la |el |o )?[“‘«"\']?('+term+r')[”’»"\']?(?=[.;]|$)',re.I)
def scan(text,lang,level,prov_id,act_id,*,cc,title,enabled):
    t=text;en=enabled
    if 'nd-01' in en:
        for m in old.finditer(t):
            if m[1]!=m[2] and not re.search(r'施行前|第.{1,6}条|別表|の規定|場合|この条例|この規則|ついては|による|切替え',m[0]):yield 'nd-01',*m.span(),97,'opposite direction inside defined name'
    if 'nd-02' in en:
        for m in (month if lang=='en' else unit).finditer(t):
            if m[0].startswith('月の属する月') and re.search(r'[０-９0-9一二三四五六七八九十誕生の]$',t[max(0,m.start()-4):m.start()]):continue
            yield 'nd-02',*m.span(),98 if lang=='ja' else 74,'nested or inconsistent calendar units'
    if 'nd-03' in en:
        for m in night.finditer(t):
            if re.search(r'深夜|勤務|休業|職員|給与|育児|労働|時間外',t[max(0,m.start()-150):m.end()+150]):yield 'nd-03',*m.span(),96,'night work ending at 5 pm'
    if any(k in en for k in P):yield from notices(t,en)
    if 'board' in en:
        for m in size.finditer(t):
            q=quorum.search(t,m.end(),m.end()+230)
            if q and nval(m[1])<nval(q[1]) and not re.search(r'\b(?:plus|and|appointed|additional|committee|other|ex officio|including|each|minimum|at least)\b',t[m.end():q.start()],re.I):yield 'board',m.start(),q.end(),80,'quorum above stated membership'
    if 'penalty' in en:
        for m in prison.finditer(t):
            if int(m[1])>int(m[3]) and (not m[2] or m[2].lower()==m[4].lower()) and not amend.search(t,max(0,m.start()-180),m.end()+80):yield 'penalty',*m.span(),85,'higher minimum in same stated unit'
    if 'gaps' in en:
        for m in lo.finditer(t):
            if re.search(r'\b(?:not|no) $',t[max(0,m.start()-6):m.start()],re.I):continue
            h=hi.search(t,m.end(),m.end()+400)
            if h and m[4].lower()==h[2].lower() and int(h[1])==int(m[3])+int(bool(m[2])) and not lo.search(t,m.end(),h.start()) and not re.search(r'\b(?:otherwise|exactly|including|égal|inclusive|equal|igual|exactamente|groupe|groupe[s]|dependant|dépendant|not more|usual|usually|ou mais)\b',t[m.end():h.start()],re.I):yield 'gaps',m.start(),h.end(),81,'integer missing between adjacent limits'
    if 'impossible' in en:
        for m in interval.finditer(t):
            if (not m[3] or m[3].lower()==m[6].lower()) and (int(m[2])>int(m[5]) or int(m[2])==int(m[5]) and (m[1].lower() not in ('at least','au moins','al menos','pelo menos') or m[4].lower()!='at most')):yield 'impossible',*m.span(),86,'empty interval even with fractional units'
    if 'exception' in en:
        for m in exclude.finditer(t):
            if int(m[2])>=int(m[4]):yield 'exception',*m.span(),80,'exception threshold covers trigger'
    if 'contradictions' in en:
        prev={}
        for m in duty.finditer(t):
            key=(m[1].lower(),m[4].lower())
            if qual.search(m[0]) or key[1].startswith('not '):continue
            p=prev.get(key);prev[key]=m
            if p and bool(m[3])!=bool(p[3]) and m.start()-p.end()<100 and not qual.search(t,p.end(),m.start()):yield 'contradictions',p.start(1),m.end(),88,'matched actor and action; opposite duties'
    if 'circles' in en:
        prev={}
        for m in definition.finditer(t):
            a,b=(s.lower().strip() for s in m.groups())
            if a==b and re.search('means [“‘«]',m[0],re.I):yield 'circles',*m.span(),82,'definition returns same term'
            elif (b,a) in prev and m.end()-prev[(b,a)]<=500:yield 'circles',prev[(b,a)],m.end(),85,'two definitions return to starting term'
            prev[(a,b)]=m.start()
