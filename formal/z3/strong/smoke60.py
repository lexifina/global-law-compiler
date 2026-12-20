import mark60 as m,pyarrow.compute as pc
from memo import ask
ex=[
 ('Art. 12. O pagamento será feito em dez dias, observando-se o disposto no § 1º deste artigo.', '§ 1º (Revogado pela Lei nº 1.234, de 2021).','§ 1º A conta será verificada.'),
 ('Section 13 Payment must be made subject to subsection (1) of this section.', '(1) Repealed.', '(1) The sum shall be due immediately.'),
 ('Artículo 13 El plazo será fijado de conformidad con lo dispuesto en el apartado 1 de este artículo.', '1. Derogado.', '1. La fecha es la del registro.'),
 ('Article 13 Le paiement est fait conformément au paragraphe 1 du présent article.', '(1) Abrogé.', '(1) La demande doit être écrite.'),
 ('§ 13 Die Zahlung ist zu leisten gemäß Absatz 1 dieses Paragraphen.', '(1) (weggefallen)', '(1) Das Datum ist zu prüfen.'),
 ('Articolo 13 Il pagamento deve essere effettuato secondo quanto disposto dal comma 1 del presente articolo.', '1. Abrogato.', '1. La domanda deve essere scritta.')]
if __name__=='__main__':
 hit=clear=neg=0
 for (head,d,s),lang in zip(ex,m.lex):
  for target,other in [(d,s),(s,d)]:
   sib=other.replace('1','2',1)
   for tail in ('','\n'+sib):
    t=head+'\n'+target+tail
    assert pc.match_substring_regex([t],pattern=m.cue)[0].as_py(),t
    q=list(m.parse(t));assert len(q)==1,(lang,t,q)
    tag,k,op,args,links=q[0];a=ask(k,op,**args);assert all(t[i:j] for role,i,j in links)
    if target==d:assert a['status']=='candidate';hit+=1
    else:assert a['status']=='clear' and 'control' in a;clear+=1
    for z in ['“'+t+'”',t+'\n'+target,t+'\n'+sib+'\n'+target, head+'\n'+sib,head+'\n[...]\n'+target,head+'\n',head+'\n'+target+' not repealed',head+'\n '+target+'\nArt. 2. text',head+'\n\n'+target,head+'\n'+target+'\n…',head[:-1]+' except.\n'+target,head+'\n1-A '+target,head.replace(' 1º',' 3º').replace(' 1 ',' 3 ').replace('(1)','(3)')+'\n'+target]:
     assert not list(m.parse(z)),(lang,z);neg+=1
 print(hit,clear,neg)
