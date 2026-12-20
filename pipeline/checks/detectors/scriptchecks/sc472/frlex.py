import json,sys,gzip,collections,re,hashlib
sha=lambda x:hashlib.sha256(x.encode()).hexdigest()
base='''administration administrative administratif administratives administratifs administrateur administrateurs administrée autorisation autorisations autorité autorités autorisé autorisée autorisées autorisés conformément dispositions disposition application applicable applicables notamment fonctionnement établissement établissements organisation organisations représentation représentant représentants représentative représentatives réglementation réglementaire réglementaires notification notifications publication publications information informations communication communications commission conditions condition compétences compétence compétente compétentes compétence obligation obligations obligatoire obligatoires procédure procédures instruction instructions demande demandeur demandeurs demandes décision décisions délibération délibérations intéressés intéressées intéressé intéressée département départements départemental départementale départementaux départementales ministériel ministériels ministérielle ministérielles gouvernement modification modifications renouvellement déclaration déclarations responsabilité responsabilités responsable responsables bénéficiaire bénéficiaires enregistrement dénomination identification justification justifications justificatifs nécessaires nécessaire documents document documentation prescriptions prescription attestation attestations composition nomination nominations désignation détermination exécution exceptionnelle exceptionnellement indépendamment préalablement respectivement directement exclusivement éventuellement également régulièrement immédiatement expressément particulièrement dispositions suivantes suivant suivants suivante paragraphes paragraphe articles article mentionné mentionnés mentionnées mentionnée personne personnes professionnelle professionnelles professionnels professionnel enseignement formation formations établissement association associations territoriales territoriale collectivité collectivités sécurité protection environnement développement aménagement construction transport transports circulation habilitation surveillance consultation participation installation installations fonctionnement équipement équipements exploitation exploitant exploitants entreprise entreprises dérogation dérogations vérification autorisation interdiction intervention certificat certificats reconnaissance connaissance correspondance correspondant correspondante correspondants correspondantes réception conformément accompagnée accompagnés accompagnées accompagnement arrondissement arrondissement municipalité commune communes communal communale communales communaux modalités exigences conditions respectivement ressources services service intérieur intérieure publiques publique publics public spécifiquement soumissionnaire soumissionnaires concessionnaire concessionnaires adjudicateur adjudicateurs'''.split()
var=collections.defaultdict(set)
for w in set(base):
 for i in range(1,len(w)-2):
  p,c,s=w[:i],w[i],w[i+1:]
  for v in (p+s,p+c+c+s,p+s[0]+c+s[1:]):
   if v not in base:var[v].add(w)
lex={k:next(iter(v)) for k,v in var.items() if len(k)>=8 and len(v)==1 and k not in {'publiques','communes','formations','personnes','réglementaire'}}
for k in "resources foration accompagnes autorises intéresses mentionnes formatons commmission".split():lex.pop(k,None)
def matches(t,l):
 if l!='fr':return
 for m in re.finditer(r'\b[a-zàâçéèêëîïôûüœ]{8,}\b',t):
  a,b=m.span();z=m[0]
  if z not in lex or t.count(z)!=1 or min(a,len(t)-b)<8:continue
  if re.search(r'[|\t\f│¦‖#]|\S {3,}\S|\bsic\b',t[max(0,a-65):b+65]):continue
  yield a,b,3 if lex[z] in t.split() else 2 if len(z)>10 else 1
if __name__=='__main__':
 hits=[];nums=collections.Counter();good=collections.Counter()
 for line in (r for p in sys.argv[1:] for r in gzip.open(p)):
  u,h,act,i,t=json.loads(line);nums[u]+=1
  for a,b,n in matches(t,'fr'):hits.append([u,h,act,i,sha(t),a,b,n,t[a:b]])
 print(nums,len(hits),collections.Counter(x[0] for x in hits));print(collections.Counter(x[-1] for x in hits).most_common(25));json.dump(hits,open('hits.json','w'))
