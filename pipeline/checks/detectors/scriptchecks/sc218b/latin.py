import re,sys,json,gzip,hashlib,collections
sha=lambda x:hashlib.sha256(x.encode()).hexdigest()
groups={
'pt': [('em para com por que sob','os as uma um este esta'),('para com que sob','o a'),('no do ao o neste desse pelo deste cada por','artigo número diploma decreto regulamento prazo contrato processo serviço ministério governo conselho regime direito disposto âmbito exercício acordo ponto período caso efeito pessoal relatório documento estado pedido local acto ato'),('na da pela nesta a cada dessa desta','lei portaria alínea data presente forma entidade comissão decisão administração área pessoa autoridade resolução licença aplicação assembleia publicação execução parte atividade actividade proposta situação disposição respectiva sede matéria norma'),('dos nos aos os pelos destes','artigos números termos serviços membros órgãos direitos processos efeitos casos interessados titulares trabalhadores procedimentos contratos'),('das nas as pelas','alíneas disposições entidades condições regras competências pessoas autoridades normas medidas atividades')],
'es':[('en por para con que sobre según entre','los las una un el la'),('del al el este dicho cada','artículo apartado decreto reglamento plazo órgano procedimiento consejo presente contrato derecho registro acuerdo informe ministerio servicio punto ejercicio personal régimen estado gobierno documento importe proyecto día caso expediente párrafo cumplimiento ámbito objeto número tribunal'),('de','artículo conformidad acuerdo aplicación derecho forma carácter fecha'),('la esta dicha cada','ley orden resolución comisión disposición fecha presente forma parte administración comunidad autoridad persona solicitud información publicación declaración entrada norma materia entidad actividad propuesta realización autorización cuantía'),('los','artículos apartados términos derechos órganos servicios casos efectos interesados procedimientos miembros requisitos contratos documentos'),('las','disposiciones normas entidades personas condiciones medidas actuaciones autoridades')],
'it':[('per con che tra entro secondo','il la le gli un una'),('del al il nel dal sul ogni','presente decreto regolamento comma termine diritto consiglio provvedimento periodo ministero servizio giorno contratto procedimento presidente personale caso numero testo codice documento piano territorio medesimo settore rapporto relativo progetto mese primo secondo valore limite rispetto rilascio controllo'),('della alla la nella dalla sulla ogni','legge data presente disposizione parte domanda commissione regione norma materia pubblicazione deliberazione gestione relazione procedura disciplina domanda funzione misura decorrenza durata stessa lettera tabella relativa proposta'),('di','cui legge seguito diritto competenza applicazione controllo vigilanza durata concerto riferimento'),('dei ai gli nei dagli degli agli i','commi articoli sensi fini servizi termini soggetti limiti casi diritti membri requisiti rapporti lavori contratti'),('delle alle le nelle dalle','disposizioni norme condizioni regioni amministrazioni procedure misure funzioni risorse spese autorità modalità attività')]
}
terms={l:{p+q:p+' '+q for ps,qs in g for p in ps.split() for q in qs.split()} for l,g in groups.items()}
for l in terms:
 for w in 'comuna como comas parao pela para conun conuna nella della chegli alcaso personale alloggio perda pela queo comum sobrela queum cadaum entroil'.split(): terms[l].pop(w,None)
 terms[l]={w:s for w,s in terms[l].items() if len(w)>=5}
for l,d in terms.items():
 for w in 'apresente poros ocaso aparte comune dellato enlas delas delloro ilcaso entela alldato'.split():d.pop(w,None)
 for s in list(d.values()):
  p,q=s.split()
  if len(q)>=3:d[p+q.capitalize()]=s
terms['pt']['apresente']='a presente'
citation={'it':r'(?:[Aa]rticolo|comma)[1-9][0-9]{0,2}', 'es':r'(?:[Aa]rtículo|apartado)[1-9][0-9]{0,2}', 'pt':r'Artigo[1-9][0-9]{0,2}\.º'}
def matches(t,l):
 for m in re.finditer(r'(?<![\w@./-])'+citation[l]+r'(?= )',t):
  if t.count(m[0])==1:yield *m.span(),1
 if l=='pt':
  for m in re.finditer(r'\b(?:artigo[1-9]\d{0,2}\.º|[1-9]\d{0,2}\.º(?:do|da))(?= )',t):
   if t.count(m[0])==1:yield *m.span(),1
 for m in re.finditer(r'(?<![\w@./-])[a-zA-Zàèéìòùáíóúñüâêôãõç]+(?![\w/-])',t):
  w=m[0]
  if w in ('chele','agliarticoli') or 'lel n.º' in t:continue
  follows={'perle':'politiche','perla':'sottoscrizione|parte|previdenza|prima','deforma':'efectiva','conla':'solicitud','secondole':'norme'}
  if w in follows and not re.match(' ('+follows[w]+r')\b',t[m.end():]):continue
  if w=="apresente" and not re.match(r" (?:lei|portaria|resolução|deliberação|decisão|diretiva|disposição|versão|ordem)\b",t[m.end():]):continue
  if w in terms[l] and t.count(w)==1:yield *m.span(),0
if __name__=='__main__':
 counts=collections.Counter();hits=[]
 for p in sys.argv[1:]:
  for line in gzip.open(p):
   u,commit,act,i,t=json.loads(line);counts[u]+=1
   for x,b,n in matches(t,u[:2]):hits.append([u,commit,act,i,sha(t),x,b,n,t[x:b]])
 hits=[list(x) for x in sorted(set(map(tuple,hits)))];print(sum(counts.values()),len(hits),collections.Counter((x[0][:2],x[-1]) for x in hits).most_common(60));json.dump(hits,open('hits.json','w'))
