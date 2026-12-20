import sys,re,time,json,collections
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from refs import *
import pyarrow as pa,pyarrow.compute as pc
counts=collections.Counter()
def flags(k,x,l,cc,title=''):
 d=CHECKS[k];assert l in d['langs']
 ok=pc.match_substring_regex(pa.array([x]),pattern=d['gate'])[0].as_py()
 r=list(scan(x,l,'acts','P','A',title=title,cc=cc,enabled={k})); assert ok or not r,(k,x)
 assert all(a==k and 0<=i<j<=len(x) and 0<=s<=100 for a,i,j,s,_ in r)
 return [x[i:j] for a,i,j,s,_ in r]
def trial(k,l,cc,x,y,bad,title=''):
 a=flags(k,x,l,cc,title);b=flags(k,y,l,cc,title);assert a==[bad] and not b,(k,l,x,a,b,bad)
 counts[k]+=1
for i in range(40):
 p='– Ω %d. '%i
 # Draw forty different act numbers from the held key table, rotating languages.
 l=D_LANG[i%3];(k,(day,n,c))=sorted((k,v) for k,v in DK.items() if k.startswith(l+':') and v[0][-2:]!='15')[i*3]
 _,kind,yr,s=k.split(':');y,m,d=map(int,day.split('-'));mo=list(MONTH[l])[m-1]
 def txt(t):return {'fr':f'{kind} n° {yr}-{s} du {t} {mo} {yr}', 'it':f'{kind} {t} {mo} {yr}, n. {s}', 'pt':f'{kind} n.º {s}/{yr}, de {t} de {mo}'}[l]
 z=txt(d+10 if d<=18 else d-10);trial('nc-01',l,l,p+z,p+txt(d),z)
 l=list(SERIES)[i%len(SERIES)];names=list(SERIES[l]);good=names[0];bad=names[1];k=sorted(k for k,v in EK.items() if v[0]=='EEC' and re.fullmatch('(?:[67]\\d|8\\d|9[0-2])/\\d{1,4}',k))[i]
 z=k+'/'+bad;trial('nc-07',l,'be',p+z,p+k+'/'+good,z)
 lang,h,r,x,y=[('pt','Onde se lê','deve ler-se','número anterior','artigo anterior'),('fr','Au lieu de','lire','article précédent','article 6'),('en','Instead of','read','previous paragraph','following paragraph'),('es','Donde dice','debe decir','párrafo siguiente','artículo siguiente'),('it','Dove è scritto','leggasi','articolo precedente','comma precedente')][i%5]
 def corr(a,b):return p+h+' : «'+a+'», '+r+' : «'+b+'»'
 trial('na-04',lang,lang,corr(x,y),corr(x,x),x)
 a,b,c,d=i+1,i+2,i+3,i+4;h='Onde se lê';r='deve ler-se';x=f'artigos {a}.º e {b}.º';y=f'artigos {b}.º e {c}.º';
 trial('na-11','pt','pt',corr(x,y),corr(x,f'artigos {b}.º e {d}.º'),x)
 z=['Beschwerde','Erlaubnis','Genehmigung','Anmeldung'][i%4];x=f'({1})\n{p}Antrag.\n(2)\n Die {z} ist zulässig.\n(3)\n Die {z} nach Absatz '
 trial('nb-01','de','de',x+'1',x+'2',z+' nach Absatz 1')
 x=p+f'Die unterbliebene Erwähnung von § {i+10}a beruht auf einem Redaktionsversehen.'
 trial('nb-02','de','de',x,x.replace('beruht auf','beruht nicht auf'),'unterbliebene Erwähnung')
 z=['Nelson-Marlborough Region','Chatham Islands County'][i%2]
 trial('map','en','nz',p+'in the '+z,p+'in the former '+z,z,'Local Act '+str(1996+i%30))
 cc,l,phrase,z,neg=[('br','pt','a multa é de ','Cr$ '+str(i+11),'reais'),('hr','hr','novčanom kaznom od ',str(i+900)+' kuna','eura'),('es','es','multa de ',str(i+2)+' pesetas','euros'),('de','de','Geldbuße von ',str(i+21)+' DM','EUR'),('it','it','ammenda di ','lire '+str(i+400),'convertiti'),('pt','pt','coima de ',str(i+10)+' escudos','€')][i%6]
 trial('money',l,cc,p+phrase+z,p+phrase+z+' ('+neg+')',z)
assert counts=={k:40 for k in CHECKS};print('positive and clean twin passed',counts)
for x in ['(EU) No 641/2009','(EC) No 641/2009','Directive 80/181/EC, Euratom','(EC) No 1907/2006','(EU) 2016/679']:
 assert not flags('nc-07',x,'en','ie')
for z in ['legge 17 aprile 1987, n. 183','regione legge 5 aprile 1987, n. 183','legge 20 aprile 1987, n. 183']:
 assert not flags('nc-01',z,'it','it')
for z in ['onde se lê'+' '*300,'onde se lê'+(' x,'*100),'1/2/3/4\n'+'Aa1'*96]:
 t=time.monotonic();q=list(scan(z*150,'pt','acts','p','a',title='',cc='pt',enabled=set(CHECKS)));assert not q; print('hostile',len(z)*150,round(time.monotonic()-t,3))
