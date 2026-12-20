import re,json,hashlib
sha=lambda z:hashlib.sha256(z.encode()).hexdigest()
lex='''presente artigo artigos diploma decreto portaria regulamento regulamentação aplicação disposições disposição legislação república assembleia ministério ministro secretário despacho deliberação resolução publicação aprovação execução administração administrativo administrativa administrativos procedimento procedimentos processo processos documento documentos documentação informação informações autorização identificação comunicação competência competências competente competentes organismo organismos entidade entidades respetivo respetiva respetivos respetivas responsabilidade responsabilidades responsável estabelecimento estabelecimentos funcionamento organização condições condição exercício atividade actividades actividade atividades instituição instituições associação associações conselho comissão direção director diretor presidente serviço serviços departamento municipal município municípios nacional público pública públicos públicas regional territorial território conservação construção utilização desenvolvimento segurança direitos obrigações proteção protecção instalação instalações equipamento equipamentos requerimento requerente declaração certificado certificação fiscalização alteração alterações tratamento cumprimento incumprimento designação designadamente especialmente nomeadamente correspondente correspondentes necessários necessárias necessário prevista previsto previstos previstas referido referida referidos referidas anterior seguinte seguintes termos efeitos disposto acordo prazo número números contrato contratos intervenção transportes reconhecimento qualidade sistema sistemas financiamento pagamento avaliação apresentação realização elaboração formação concurso duração regulamentar regulamentos informação manutenção gestão propriedade representação representante representantes decisão decisões situação situações constituição atribuição estabelecido estabelecida estabelecidos constituído organização funcionamento aplicável aplicáveis respetivamente anteriormente respetivamente responsabilidade trabalhadores'''.split()
fix={}
for w in sorted(set(lex)):
 if len(w)<7:continue
 for i in range(1,len(w)-1):
  if i<len(w)-2 and w[i]!=w[i+1]:fix[w[:i]+w[i+1]+w[i]+w[i+2:]]=w
  if w[i] in 'bdflmnrstvz':fix[w[:i]+w[i+1:]]=w
for w in [*lex,'contato','contatos','referia','referias','púbico','púbica','púbicos','púbicas','potaria','concuso','repúbica','diposto','previto','decerto','contrato','estabelecimento','aplicação','respetiva','estados','estabelecido','decreto','conselho','portaria','alteração','serviço','associação','referido','público','diretor','direção','comissão','concelho']:fix.pop(w,None)
pat=re.compile(r'(?<![\w-])[^\W\d_]{6,24}(?![\w-])')
def matches(t,l):
 out=[]
 for m in pat.finditer(t):
  z=m[0].lower();base=fix.get(z)
  if l!='pt' or not base or re.search(r'-\s*$',t[:m.start()]):continue
  score=100*bool(re.search(r'\b'+base+r'\b',t,re.I))+30*(len(base)==len(z))+len(z)
  out.append((m.start(),m.end(),score))
 return out
