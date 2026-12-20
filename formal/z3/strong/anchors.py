"""Harvest candidate source spans, not findings; inspect language and reading before retaining."""
from run1 import *
from pilots import resolver
lex={
'en':('majority of (?:the )?(?:votes|members|those|persons)','(?:day|days) (?:after|following) (?:the )?(?:day|publication|date of its publication|date of publication)','(?:referred to|specified|mentioned) in (?:section|subsection|paragraph|article)'),
'fr':('majorité (?:absolue |simple )?des (?:voix|membres|suffrages|personnes)','(?:lendemain|jours? (?:après|suivant)) (?:de |la |sa |de sa |de leur |leur |la date de |de la |de son |son )*publication','(?:visé|mentionné|prévu)\\w* (?:au|à l[’\'])(?:article|paragraphe|alinéa)'),
'es':('mayoría (?:simple |absoluta )?de (?:los )?(?:votos|miembros|presentes|asistentes)','(?:siguiente (?:al )?de |siguiente al |días (?:de|después de) )(?:su |la )?publicación','(?:previst|mencionad|indicad)\\w* en el artículo'),
'pt':('maioria (?:simples |absoluta )?d[eo]s? (?:votos|membros|presentes|pessoas)','(?:seguinte (?:ao |à |ao da )?|dias (?:após |depois d[ae] ))(?:da |a )?(?:sua )?publicação','(?:previst|mencionad|referid)\\w* no artigo'),
'de':('Mehrheit der (?:abgegebenen |anwesenden |gültigen |gesetzlichen |stimmberechtigten )*(?:Mitglieder|Stimmen)','Tag(?:e)? nach (?:der |ihrer )?(?:Verkündung|Bekanntmachung|Veröffentlichung)','(?:genannten|nach) (?:in )?(?:§|Artikel)'),
'nl':('meerderheid (?:der |van (?:de )?)(?:uitgebrachte |aanwezige |geldige )*(?:stemmen|leden|personen)','dag na (?:de )?(?:datum van |dag van |de )?(?:bekendmaking|uitgifte|publicatie|plaatsing)','(?:bedoeld|genoemd) in artikel'),
'pl':('większości[ąa] (?:oddanych |ważnie |ważnych )*(?:głosów|członków)','(?:dni|miesięcy|miesiąca) od (?:dnia )?(?:jej )?ogłoszenia','(?:mowa|określon\\w+) w art\\.'),
'ro':('majoritat(?:ea|e) (?:simplă |absolută |a )*(?:voturilor|membrilor|celor prezenți)','(?:zile|luni) de la (?:data )?public[ăa]rii','(?:prevăzut|menționat)\\w* la art\\.'),
'it':('maggioranza (?:assoluta |semplice )?(?:dei |di |degli )?(?:voti|membri|presenti|componenti)','(?:successivo a quello della |giorni (?:dopo la |dalla ))(?:sua )?pubblicazione','di cui all[’\']art'),
'zh':('(?:全体|出席|全體).{0,15}(?:过半数|過半數|三分之二)','(?:公布|发布|發布)之?日(?:起|後|后)[零一二三四五六七八九十百0-9]+日','第[零一二三四五六七八九十百0-9]+[条條]')}
where={'en':['index/ke','index/ie','index/gb','nat2/index/eu','index/au'],'fr':['index/ga','index/sn','index/cd','index/mc','nat2/index/fr-jo-r3'],'pt':['index/ao','index/mz','index/pt'],'es':['index/mx','index/es','index/co'],'de':['index/de','nat2/index/de-bgbl','index/ch'],'nl':['index/nl','index/sr'],'pl':['index/pl','local/index/pl-monkach'],'ro':['index/md','index/ro'],'it':['index/it','index/ch'],'zh':['index/cn','index/tw']}
from transfer import compile_act as match
from collections import Counter
def work():
 ready();xs={x['path']:x for x in jobs()};folder=Path('anchors');folder.mkdir(exist_ok=True)
 # One single-process harvest; early stop on sufficient diverse acts in each bin.
 for l in ['pl','ro','es','nl','de','zh','it','en','fr','pt']:
  regex=[re.compile(e,I) for e in lex[l]];c=Counter()
  for h in where[l]:
   ready()
   if h not in xs:continue
   x=xs[h];n=Counter();d,sel,p=inventory(x,n);d={a:s for a,s in d.items() if s['lang'] in (l,'und','mul',"['en']")}
   tree=resolver(x,d,n) if x['cc'] in accepted and x['path']=='index/'+x['cc'] else lambda s,t:None
   dest=folder/(l+'-'+digest(h)[:10]);dest.mkdir(exist_ok=True);w=Sink(dest/'anchors.parquet');u=Counter()
   with gzip.open(dest/'tree_faults.jsonl.gz','wt') as ff:
    fault=Fault(ff)
    for a,items in acts(x,d,sel,p,n):
     def save(op,spans,what):
      if op in got or c[op]>=18:return
      got.add(op);rows={}
      for k,role,i,j in spans:
       if k not in rows:
        _,la,t=next(b for b in items if b[0]==k);s=dict(d[a],provision=k,index_label=la)
        r=tree(s,t) or trees1.fallback(t,'no unique accepted provision bridge for source slice',fault,**s);rows[k]=r
       add(rows[k],role,rows[k]['text'][i:j],i,j,via='anchor')
      c[op]+=1;u[op]+=1;w.put(a,'anchor',op,l,dict(spans=spans,rules=rows,args=what))
     got=set();hits=[]
     for k,la,t in items:
      if not (10<len(t)<7500):continue
      for z,reg in enumerate(regex):
       if z==2:continue
       if (m:=reg.search(t)):save('AC'[z],[[k,('population','event')[z],*m.span()]],{})
      if c['B']<18 and 'B' not in got:
       for _,op,arg,sp in local(t,l):
        if op=='bounds' and arg['lower']<arg['upper']:
         save('B',[[k,'band',*sp[0]]],arg);break
      if c['E']<18 and re.search(r'\d',t):hits.append((k,la,t))
     if hits:
      for _,op,arg,links in match(items,l):
       if len(links)==2 and arg['need'][0] in arg['provides']:
        save('E',links,arg);break
     if min(c[k] for k in 'ACBE')>=18:break
   w.close();print(l,h,len(d),dict(c),flush=True)
   if min(c[k] for k in 'ACBE')>=18:break
if __name__=='__main__':work()
