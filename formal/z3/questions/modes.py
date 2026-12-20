"""Two narrow grammars; event constants are joint vocabulary, never the result of the other parse.
No free-text entailment. SG: test versions together, not an assertion that both apply.
"""
from scenario import *
import re
# actor action trigger place binding_unit object
cases='''
life state arbitrarily-deprive exercise-of-power RW one-act any-person-life
work worker strike-infringing-anothers-freedom-at-work exercise-of-strike RW one-act other-worker
group state discriminate-for-membership Rwandan-in-political-party RW one-act that-member
judge judge join-and-be-member joining-while-in-office RW one-act political-party
print responsible-authority print-and-publish-in-English-and-French publication CA one-document parliamentary-statute
read interpreter interpret-consistently-with-preserving-and-enhancing-multicultural-heritage interpretation CA one-reading Charter
sit Parliament sit-at-least-once each-twelve-months CA one-period parliamentary-sitting
chest ship-operator carry-on-board operation-of-ship SG per-ship medicine-chest-with-readily-understandable-instructions
radio shipowner ensure-carriage-on-board operation-of-ship SG per-own-ship complete-current-list-of-medical-advice-radio-stations
cook age17-seafarer work-as-cook onboard-work SG one-job ship
name business-proprietor have-both-registered before-doing-business SG one-business person-and-business-name
notice licensee notify-Chief-Licensing-Officer end-of-individual-education-service-engagement SG one-cessation licensees-early-childhood-development-centre
'''
C={k:event(*slots) for k,*slots in map(str.split,cases.strip().splitlines())}
# A. Core grammar, with tails limited to attested qualifications
rx={
'life':[r'\(2\) (No one shall) be arbitrarily deprived of his or her life\.',r'\(2\) (Nul ne peut) être arbitrairement privé de la vie\.'],
'work':[r'The right of workers to strike is permitted and is exercised within the limits provided for by the law\. This right (shall not) be exercised in a manner that infringes upon somebody else’s freedom at work, which is guaranteed to everyone\.',r'Le droit des travailleurs à la grève est reconnu et s’exerce dans les conditions définies par la loi\. L’exercice de ce droit (ne peut pas) porter atteinte à la liberté d’autrui au travail, reconnue à chacun\.'],
'group':[r'\(2\) (No Rwandan shall) be subject to discrimination on grounds of membership in a given political organisation, or non-membership in a political organisation\.',r'\(2\) (Aucun Rwandais ne peut) faire l’objet de discrimination fondée sur son appartenance à une quelconque formation politique ou la non-appartenance à une formation politique\.'],
'judge':[r'\(1\) Judges, prosecutors, soldiers, police officers and members of the National Intelligence and Security Service (are prohibited) from being members of political organisations\.',r'\(1\) Les juges, les officiers de poursuite judiciaire, les militaires et les policiers ainsi que les membres du Service national de Renseignements et de Sécurité (ne sont pas autorisés) à adhérer à des formations politiques\.'],
'print':[r'18 \(1\) The statutes, records and journals of Parliament (shall(?: not)?) be printed and published in English and French and both language versions are equally authoritative\.\(89\)',r'18 \(1\) Les lois, les archives, les comptes rendus et les procès-verbaux du Parlement (sont imprimés) et publiés en français et en anglais, les deux versions des lois ayant également force de loi et celles des autres documents ayant même valeur\.\(89\)'],
'read':[r'27 This Charter (shall(?: not)?) be interpreted in a manner consistent with the preservation and enhancement of the multicultural heritage of Canadians\.',r'27 Toute interprétation de la présente charte (doit) concorder avec l’objectif de promouvoir le maintien et la valorisation du patrimoine multiculturel des Canadiens\.'],
'sit':[r'5 There (shall(?: not)?) be a sitting of Parliament and of each legislature at least once every twelve months\.\(84\)',r'5 Le Parlement et les législatures (tiennent) une séance au moins une fois tous les douze mois\.\(84\)']}
for k,x in {
'chest':'A medicine chest with readily understandable instructions @ be carried on board every ship',
'radio':'A shipowner @ ensure that a complete and up-to-date list of radio stations through which medical advice can be obtained is carried on board (?:his|the shipowner’s) ship',
'cook':'((?:No|A) seafarer below 18 years of age (?:shall|must)(?: not)?) be employed or engaged,? or work,? as a ship’s cook',
'name':'Subject to the provisions of this Act, before a person carries on business in Singapore, the person and the person’s business name @ be registered',
'notice':'A licensee @ notify the Chief Licensing Officer of the cessation of the engagement of any individual to provide any educational service at the licensee’s early childhood development centre'}.items():rx[k]=[r'\(1\) '+x.replace('@','((?:shall|must)(?: not)?)')+r'\.']

def syntax(s,i):
 z=[(k,m) for k,p in rx.items() if (m:=re.fullmatch(p[i%len(p)],s))];require(len(z)==1,'outside command template');k,m=z[0]
 n=len(re.findall(r'\b(?:No|ne|not|prohibited)\b',m[1]));require(n<2)
 return C[k].copy(),m.span(1),-1 if n else 1
# B. Lexical frames with local negator, boundaries from token locations
anchors='''
life one arbitrarily deprived life | peut arbitrairement privé vie
work workers strike infringes freedom work | grève porter atteinte liberté travail
group Rwandan discrimination membership political | Rwandais discrimination appartenance politique
judge Judges members political organisations | juges adhérer formations politiques
print statutes Parliament printed published English French | lois Parlement imprimés publiés français anglais
read Charter interpreted consistent preservation enhancement multicultural | charte interprétation concorder maintien valorisation multiculturel
sit sitting Parliament once twelve months | Parlement séance moins douze mois
chest medicine chest readily instructions carried every ship
radio shipowner complete date list radio stations medical advice carried
cook seafarer below 18 work ship cook
name before carries business Singapore person name registered
notice licensee notify Officer cessation engagement educational centre
'''
def lexical(s,fr):
 t=list(re.finditer(r'\w+',s));w=[x[0] for x in t];names=[]
 for row in anchors.strip().splitlines():
  k,seq=row.split(' ',1);lang=seq.split('|')
  if len(lang)>fr and set(lang[fr].split())<=set(w):names.append(k)
 require(len(names)==1,'ambiguous subject');k=names[0]
 if fr:
  token=next(x for x in ('peut','autorisés','imprimés','doit','tiennent') if x in w);j=w.index(token)
  if 'ne' in w:
   sign=-1;i=2 if 'Aucun' not in w and 'Nul' not in w else 1
   if i==2:i=w.index('ne')
   if w[j+1]=='pas':j+=1
  else:sign=1;i=j-int(token=='imprimés')
 else:
  j=next(j for j,u in enumerate(w) if u in ('shall','prohibited','must'));i=j-int(w[j]=='prohibited')
  if 'No' in w:i=w.index('No')
  if k=='cook':i=w.index('seafarer')-1
  if w[j+1]=='not':j+=1
  sign=-1 if {'prohibited','No','not'}&set(w) else 1
 return C[k].copy(),(t[i].start(),t[j].end()),sign

def translate(q):
 k=q['type'];require(k in ('polarity','duties','precedence'));lang=k=='polarity';rank=k=='precedence';ea=[];eb=[];a=[];b=[]
 for i,d in enumerate(q['docs']):
  s=d['text'];require(d['lang']==('fr' if lang and i else 'en'));e,p,h=syntax(s,i);f,r,j=lexical(s,int(d['lang']=='fr'))
  require((e['place']=='SG')!=lang);ea.append(e);eb.append(f)
  if rank:
   # pre-stated test ranks, not inferred from the editions
   a.append(A(i,0,3,1,'stipulate equal weight for both subsection (1) extracts'));b.append(B(i,s,0,s.index(')')+1,1))
  x=A(i,*p,h if rank else ('must' if h==1 else 'forbid'),'force of command on proposed event');y=B(i,s,*r,j if rank else {1:'must',-1:'forbid'}[j])
  if rank:a.append(x);b.append(y)
  else:a.append([x]);b.append([y])
 note=['Project only onto the named event. No converse implication. The proposed actor includes an assumed responsible party for passive commands.']
 if lang:note+=['Assume equal status. Read present indicatives as commands. Compare only the specified instance, not translation equivalence.']
 else:note+=['Treat the enactment and held wording of one section as two rules for the experiment only.'+(' Stipulate equal rank one each. Positive means require, negative means forbid.' if rank else '')]
 return conditional(q,[a] if rank else a,[b] if rank else b,ea,eb,[e['place'] for e in ea],note,('English','French') if lang else ('passed','held'))

def source():yield from read('modes/sample.json')
def checks():
 from copy import deepcopy
 sample=list(source());n=0
 for k in ['duties','polarity','precedence']:
  pair=[q for q in sample if q['type']==k and ' shall ' in q['docs'][0]['text'] and 'No ' not in q['docs'][0]['text'] and 'shall not' not in q['docs'][0]['text']];base=pair[1]
  for i,result in enumerate([False,True,None,None,None,None,None]):
   q=deepcopy(base);d=q['docs'][0];s=d['text']
   if i==1:s=s.replace('shall','shall not')
   if i==2:q['docs'][1]=deepcopy(pair[0]['docs'][1])
   if i==3:s=s.replace('shall','may')
   if i==4:s=s.replace('shall','shall never')
   if i==5:q['docs'][1]['lang']='de'
   if i==6:s=s.replace('shall','except sometimes shall')
   d.update(text=s,sha=sha(s));trial(q,translate,result);n+=1
 print(n,'controls')
def corrupt(c):
 d=c['reader_card'];s=d['readback'];k=c['type'];u=c['rows'][0][1 if k=='precedence' else 0];v={'must':'forbid','forbid':'must','1':'-1','-1':'1'}[u]
 if k=='precedence':s=s.replace('gives effect '+u,'gives effect '+v,1).replace('1 to '+u,'1 to '+v,1)
 else:s=s.replace('gives first '+u,'gives first '+v,1).replace('“'+u+'”','“'+v+'”',1)
 assert s!=d['readback'];return {**d,'readback':s}
if __name__=='__main__':batch('modes',source,translate,checks,'back.json','independent panel modes',corrupt)
