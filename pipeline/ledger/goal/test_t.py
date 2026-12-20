"""Simple unit witnesses; separate from blind language/control challenge."""
from temporal import check
pairs=[('Pursuant to section 2, an operator shall register.', 'Section 1 comes into force on 1 May 2025.','Section 2 comes into force on 1 May 2026.','Section 2 is repealed without replacement.'),('Die Registrierung muss nach § 2 erfolgen.','§ 1 tritt am 1. Mai 2025 in Kraft.','§ 2 tritt am 1. Mai 2026 in Kraft.','§ 2 wird ersatzlos aufgehoben.'),('La demande doit être déposée conformément à l’article 2.','L’article 1 entre en vigueur le 1 mai 2025.','L’article 2 entre en vigueur le 1 mai 2026.','L’article 2 est abrogé sans remplacement.'),('El permiso se concede conforme al artículo 2.','El artículo 1 entra en vigor el 1 de mayo de 2025.','El artículo 2 entra en vigor el 1 de mayo de 2026.','El artículo 2 queda derogado sin reemplazo.'),('De melding is vereist krachtens artikel 2.','Artikel 1 treedt op 1 mei 2025 in werking.','Artikel 2 treedt op 1 mei 2026 in werking.','Artikel 2 vervalt zonder vervanging.'),('Il permesso di cui all’articolo 2 è richiesto.','L’articolo 1 entra in vigore il 1 maggio 2025.','L’articolo 2 entra in vigore il 1 maggio 2026.','L’articolo 2 è abrogato senza sostituzione.'),('Wymaga się pozwolenia, o którym mowa w art. 2.','Art. 1 wchodzi w życie dnia 1 maja 2025 r.','Art. 2 wchodzi w życie dnia 1 maja 2026 r.','Uchyla się art. 2 bez zastąpienia.'),('A licença é exigida nos termos do artigo 2.º','O artigo 1.º entra em vigor em 1 de maio de 2025.','O artigo 2.º entra em vigor em 1 de maio de 2026.','É revogado o artigo 2.º sem substituição.')]
def kinds(a,b,c):return [e['type'] for e in check([('1',a),('2','…'),('3',b),('4',c)]) if e['flag']]
for i,(a,b,c,d) in enumerate(pairs):
 assert kinds(a,b,c)==['nb-07'],(i,kinds(a,b,c))
 assert not kinds(a,b,c.replace('2026','2025'))
 assert kinds(a,b,d)==['nb-08'],(i,kinds(a,b,d))
 assert not kinds(a.replace('2','5'),b,d)
print('8 languages x 4 checks passed')
a,b,c,d=pairs[0];assert not kinds(a,b,d+' Transitional rules continue.') and not kinds(a.replace('2','2 of the Act'),b,c)
print('external and savings abstentions passed')
