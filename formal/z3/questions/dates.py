"""Distinct event parsers. Shared small dictionaries; no shared alignment or span output.
EU current and historical citation profiles. CH explicit title families. ES BOE court formula.
"""
from bind import *
import re,datetime as dt,copy
months={'es':'enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre','en':'january february march april may june july august september october november december','de':'januar februar märz april mai juni juli august september oktober november dezember'}
card=['cero','uno','dos','tres','cuatro','cinco','seis','siete','ocho','nueve','diez','once','doce','trece','catorce','quince','dieciséis','diecisiete','dieciocho','diecinueve','veinte','veintiuno','veintidós','veintitrés','veinticuatro','veinticinco','veintiséis','veintisiete','veintiocho','veintinueve','treinta','treinta y uno']
def iso(d,m,y,l):return str(dt.date(int(y),months[l].split().index(m.lower())+1,int(d)))
def valid(d,m,y,l):
 month=dict(zip(months[l].split(),range(1,13)))[m.lower()];j=int(d);a=int(y)
 require(1800<=a<=2100 and 1<=j<=(31,28+int(a%4==0 and (a%100!=0 or a%400==0)),31,30,31,30,31,31,30,31,30,31)[month-1]);return f'{a:04}-{month:02}-{j:02}'
def cell(t,i,l,s):return [B(i,t,t.index(l),t.index(l)+len(l),s)]
def eu_a(l,u,c,r,z):
 stem=(r'Directiva (?:\(UE\) )?([0-9]{4})/([1-9][0-9]{0,3})(?:/(?:CEE|CE|UE))? (?:del Parlamento Europeo y )?del Consejo,? de (\d{1,2} de \w+ de \d{4})' if l=='es' else
 r'(?:Council )?Directive (?:\(EU\) )?([0-9]{4}|[0-9]{2})/([1-9][0-9]{0,3})(?:/(?:EC|EEC|EU))?(?: of (?:the European Parliament and of )?the Council)?(?:,? of|,) (\d{1,2} \w+ \d{4})')
 m=re.match(stem+r'(?!\w)',u,re.I);require(m,'not full directive and day');year=m[1] if len(m[1])==4 else '19'+m[1]
 code='3'+year+'L'+m[2].zfill(4);require(json.loads('{'+c+'}')=={'celex':code},'different instrument')
 d=json.loads('{'+r+'}')['dates']['adopted'];require(d and json.loads('{'+z+'}')['raw_register_dates']['dd']==[d])
 require(r.count('"adopted"')==1 and r.count(d)>=1 and ('"adopted":"'+d+'"') in r)
 j=r.index('"adopted":"')+len('"adopted":"');day=iso(*m[3].replace(' de ',' ').split(),l)
 return [[A(0,*m.span(3),day,'day attached to the named directive')],[A(2,j,j+10,d,'explicit adopted field, with the same day under dd')]]
def eu_b(l,u,c,r,z):
 v=u.lower().replace(',',' , ').split();j=1+int(v[0]=='council');require(v[j-1]=='directiva' if l=='es' else v[j-1]=='directive');j+=int(v[j] in ['(eu)','(ue)']);a,b,*reg=v[j].split('/');require(a.isdecimal() and len(a) in [2,4] and b.isdecimal() and 0<int(b)<10000 and len(reg)<=1)
 require(c.startswith('"celex":"3') and c.endswith('"'));raw=c[10:-1];require(raw[:4]==('19' if len(a)==2 else '')+a and raw[4]=='L' and raw[5:].isdigit() and int(raw[5:])==int(b) and len(raw)==9)
 i=next(i for i in range(j+1,len(v)) if v[i].isdecimal());prefix=' '.join(v[j+1:i]);
 if l=='es':
  require(prefix.replace(' ,','') in ['del consejo de','del parlamento europeo y del consejo de']);require(v[i+1]==v[i+3]=='de');day=' '.join(v[i:i+5]);date=valid(v[i],v[i+2],v[i+4],l)
 else:
  require(prefix.replace(' ,','') in ['of','of the council of','of the european parliament and of the council of',',']);day=' '.join(v[i:i+3]);date=valid(*v[i:i+3],l)
 j=u.lower().index(day);q=re.fullmatch(r'"dates":\{[^{}]*"adopted":"(\d{4}-\d\d-\d\d)"[^{}]*\}',r);require(q and z.count('"dd":')==1 and '"dd":["'+q[1]+'"]' in z)
 return [[B(0,u,j,j+len(day),date)],[B(2,r,*q.span(1),q[1])]]

names=[r'(?:Europäische[nr]? )?Menschenrechtskonvention|Konvention(?: zum Schutze? der Menschenrechte und Grundfreiheiten)?',r'Abkommen|Flüchtlingskonvention',r'Übereinkommen',r'Abkommen|Freizügigkeitsabkommen',r'Übereinkommen|Kinderrechtskonvention']
specific=['Menschenrechte und Grundfreiheiten','Rechtsstellung der Flüchtlinge','Rechtsstellung der Staatenlosen','über die Freizügigkeit','Rechte des Kindes']
short=['Menschenrechtskonvention','Flüchtlingskonvention',None,'Freizügigkeitsabkommen','Kinderrechtskonvention']
def ch_a(*texts):
 out=[];match=[]
 for i,t in enumerate(texts):
  m=re.match(('^# ' if i else '^')+r'(.{1,82}?) vom (\d{1,2}\. \w+ \d{4})(?!\w)',t);require(m)
  choices=[k for k,p in enumerate(names) if re.fullmatch(p,m[1]) and (specific[k] in t or short[k] and short[k] in m[1])]
  require(len(choices)==1,'ambiguous instrument');match.append(choices[0]);out.append([A(i,*m.span(2),iso(*m[2].replace('.','').split(),'de'),'day following vom for the treaty named here')])
 require(match[0]==match[1]);return out

def ch_b(s,t):
 def take(i,w):
  v=w.split();k=v.index('vom');raw=v[k+1:k+4];require(raw[0].endswith('.'));key=raw[2][:4];require(key.isdigit());day=' '.join(raw[:2]+[key]);date=valid(raw[0][:-1],raw[1],key,'de')
  found=[]
  for anchor,kind in [('Menschenrecht','rights'),('Flüchtling','refugee'),('Staatenlose','stateless'),('Freizügigkeit','movement'),('Kinderrechtskonvention','child'),('Kindes','child')]:
   if any(x.startswith(anchor) for x in v):found.append(kind)
  require(len(set(found))==1);return found[0],cell(w,i,day,date)
 a,b=take(0,s);c,d=take(1,t);require(a==c);return [b,d]

def j_a(a,b):
 m=re.fullmatch(r'Dada en Madrid,? a ((.+?) de (\w+) de dos mil(?: (.+))?)\.',a);require(m)
 d=1 if m[2]=='primero' else card.index(m[2]);y=2000+(card.index(m[4]) if m[4] else 0);date=iso(d,m[3],y,'es');n=re.fullmatch(r'BOE-A-\d{4}-\d+,es-tc,J2,(\d{4}-\d\d-\d\d)',b);require(n)
 return [[A(0,*m.span(1),date,'date given at end of judgment, rather than publication day')],[A(1,*n.span(1),n[1],'decisions register date for that BOE identifier')]]

def j_b(a,b):
 v=a[:-1].split();require(v[:4] in [['Dada','en','Madrid,','a'],['Dada','en','Madrid','a']]);w=' '.join(v[4:]);d,m,z=w.split(' de ');require(z.startswith('dos mil'))
 nr={s:i for i,s in enumerate(card[:21])};nr['primero']=1;nr['treinta']=30;nr['treinta y uno']=31
 def val(w):return 20+nr[w[6:].replace('é','e').replace('ó','o')] if w.startswith('veinti') else nr[w]
 date=valid(val(d),m,2000+(val(z[8:]) if len(z)>7 else 0),'es');key,h,f,time=b.split(',');require(key.startswith('BOE-A-') and h=='es-tc' and f=='J2')
 return [cell(a,0,w,date),cell(b,1,time,time)]

def translate(q):
 k=q['type'];docs=q['docs'];ls=[v['lang'] for v in docs];ss=[v['text'] for v in docs];l=ls[0]
 if k=='eu_date':
  require(len(ss)==4 and l in ['en','es'] and ls[1:]==['en']*3);a=eu_a(l,*ss);b=eu_b(l,*ss)
  basis=('Use the first directive identifier, read its attached day as adoption and match the year and number in CELEX. For two-digit years read 19xx.',
  'Register dates mean precisely the adopted field confirmed by dd. Not an effect, amendment, publication or transposition test.')
 elif k=='treaty_date':
  require(ls==['de','de']);a=ch_a(*ss);b=ch_b(*ss);basis=('Read the title or its conventional short form as the identified treaty. Compare the two treaty title dates.',
    'Test the printed calendar day only, with the held Swiss heading as reference by hypothesis. Not official status, ratification, entry into force or applicability.')
 else:
  require(k=='record_date' and ls==['es','es']);require(docs[0]['ref'].split()[0]==ss[1].split(',')[0]+'.txt');a=j_a(*ss);b=j_b(*ss);basis=('Use the signed closing formula as judicial date instead of the heading here. Match by BOE resource identifier.',
  'Read the date field as the judgment day of that decision, not effect or publication. Independent fields, not necessarily independent sources.')
 return combine(q,a,b,'Gregorian day as year-month-day',basis,'event pattern','slot parser')

def checks():
 def probe(k,t,s,value):trial(dict(type=k,source='controls',id='x',docs=[doc(v,'BOE-A-2021-123.txt' if not j else str(j),t if not j or k!='eu_date' else 'en') for j,v in enumerate(s)]),translate,value)
 for l,u in [('en','Directive 2014/56/EU of the European Parliament and of the Council of 1 May 2014'),('en','Directive 2014/56/EU of 1 May 2014'),('es','Directiva 2014/56/UE del Consejo, de 1 de mayo de 2014')]:
  for i,(src,code,date,dd,y) in enumerate([(u,'32014L0056','01','01',False),(u,'32014L0056','02','02',True),(u,'32014L0056','01','02',None),(u,'32014R0056','01','01',None),(u,'32014L0057','01','01',None),(u.replace('1 ','32 '),'32014L0056','01','01',None),(u.replace('of 1','amended on 1').replace('de 1','modificada el 1'),'32014L0056','01','01',None)]):
   probe('eu_date',l,[src,'"celex":"'+code+'"','"dates":{"adopted":"2014-05-'+date+'"}','"raw_register_dates":{"dd":["2014-05-'+dd+'"]}'],y)
 b='# Abkommen vom 28. Juli 1951 über die Rechtsstellung der Flüchtlinge'
 for d,y in [('28',False),('29',True),('32',None)]:probe('treaty_date','de',['Flüchtlingskonvention vom '+d+'. Juli 1951',b],y)
 probe('treaty_date','de',['Kinderrechtskonvention vom 28. Juli 1951',b],None)
 probe('treaty_date','de',['Übereinkommen vom 28. Juli 1951',b],None)
 u='Dada en Madrid, a treinta y uno de marzo de dos mil veintiuno.';v='BOE-A-2021-123,es-tc,J2,2021-03-31'
 for s,r,y in [(u,v,False),(u.replace(' y uno',''),v,True),(u.replace('marzo','febrero'),v,None),(u.replace('Dada','Publicada'),v,None),(u,v.replace('123','124'),None)]:probe('record_date','es',[s,r],y)
 print('31 controls: 5 positive, 5 negative, 21 refused')

def bad(c):
 b=copy.deepcopy(c['reader_card']);x=c['rows'][0][0];v=str(dt.date.fromisoformat(x)+dt.timedelta(days=1));s=b['readback'];b['readback']=s.replace(' '+x+' because',' '+v+' because',1).replace('value '+x+' differ','value '+v+' differ');require(s!=b['readback']);return b

def sample():return read('dates/sample.json')
def pin():
 out={}
 for q in sample():
  try:y=[r[0] for r in grounded(translate(q))['rows']]
  except (ValueError,KeyError,IndexError,StopIteration):y=None
  out[q['id']]=y
 once('dates/predict.json',out);return out
if __name__=='__main__':checks();pin();batch('dates',sample,translate,lambda:None,'back.json','h14',bad)
