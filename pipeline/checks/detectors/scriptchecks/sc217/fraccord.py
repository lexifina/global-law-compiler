import re,hashlib,json,gzip,sys,collections
sha=lambda s:hashlib.sha256(s.encode()).hexdigest()
f='loi disposition décision demande autorisation procédure condition mesure règle obligation déclaration convention directive personne entreprise association collectivité institution instruction prescription information modification installation opération prestation prestation dérogation publication notification attestation délibération réglementation sanction indemnité habilitation formation activité date liste durée période région demande requête assemblée'.split()
m='décret règlement paragraphe document certificat établissement organisme service chapitre titre alinéa article arrêté rapport dossier paiement délai montant projet programme dispositif département bénéficiaire arrêté accord acte équipement logement représentant demandeur'.split()
# Enumerate surface phrases: no part-of-speech inference beyond this list.
lex={}
for fem,nouns in [(True,f),(False,m)]:
 for w in nouns:
  vowel=w[0] in 'aeiouéèêàh'
  for det in ['le','la','cette','ce','cet','une','un','du','au']:
   if vowel and det in ['la','le','du','au']:continue
   if det=='ce' and vowel:continue
   lex[det+' '+w+'s']=2
   if det in (['le','ce','cet','un','du','au'] if fem else ['la','cette','une']):lex[det+' '+w]=2
   if not fem and (det=='cet' and not vowel):lex[det+' '+w]=2
  for adj in ['présent','présente','présents','présentes']:
   for det in ['le','la','les','du','des','au','aux']:
    for plural in (False,True):
     if (adj.endswith('s'),adj.rstrip('s').endswith('e'))==(plural,fem) and det in (['les','des','aux'] if plural else ['la'] if fem else ['le','du','au']):continue
     lex[det+' '+adj+' '+w+'s'*plural]=3
  for det in ['les','ces','des','aux']:
   for mod in ['mentionné','prévu','visé','indiqué','défini','fixé','pris','énuméré','déterminé']:
    if mod=='pris' and not fem:continue
    lex[det+' '+w+' '+mod+('e' if fem else '')+'s']=3
# SQL preselection via factorized alternatives
by=collections.defaultdict(list)
for z in lex:
 d,rest=z.split(' ',1);by[d].append(rest)
gate=r'\b(?:'+'|'.join('['+d[0]+d[0].upper()+']'+d[1:]+' (?:'+'|'.join(sorted(set(v)))+')' for d,v in by.items())+r')\b'
pat=re.compile(gate)
def matches(t,l):
 if l!='fr':return
 for m in pat.finditer(t):
  a,b=m.span();z=m[0];n=lex[z.lower()]
  if z.lower() in {"le demande","le mesure","le date","la représentant","la bénéficiaire","la demandeur","le liste","la listes","le personne","le région","le dates","la service"}:continue
  if re.search(r"(?:[/\-–·(]|\bou|\bet) *$",t[max(0,a-8):a]) or re.match(r" *(?:[/\-–·)]|ou\b|et\b)",t[b:]):continue
  if z.lower().split()[-1].endswith("s") and n==2:n=1
  if t.count(z)!=1 or min(a,len(t)-b)<4 or t[b] in '-/’(\'':continue
  if re.search(r'[|\t\f│¦‖#]|\S {3,}\S|\bsic\b',t[max(0,a-65):b+65]):continue
  yield a,b,n
if __name__=='__main__':
 hits=[];counts=collections.Counter()
 for p in sys.argv[1:]:
  for line in gzip.open(p):
   u,h,act,i,t=json.loads(line);counts[u[:2]]+=1
   for a,b,n in matches(t,'fr'):
    hits.append([u,h,act,i,sha(t),a,b,n,t[a:b]]);break
 print(counts,len(hits),collections.Counter(x[0] for x in hits));print(collections.Counter(x[-1].lower() for x in hits).most_common(40));json.dump(hits,open('hits.json','w'))
