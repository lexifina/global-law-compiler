"""Independent of production dictionaries. Invented, no source records. UTF-8 NFC.
Filing durations; mismatches do not purport to say which representation is correct.
"""
K={ # duration label, unit, 7/12/25/30/45/60/90/120, next qualifier
'en':('Filing period','days','seven;twelve;twenty-five;thirty;forty-five;sixty;ninety;one hundred and twenty','after notice'),
'fr':('Délai de dépôt','jours','sept;douze;vingt-cinq;trente;quarante-cinq;soixante;quatre-vingt-dix;cent vingt','après notification'),
'es':('Plazo de presentación','días','siete;doce;veinticinco;treinta;cuarenta y cinco;sesenta;noventa;ciento veinte','después de la notificación'),
'pt':('Prazo de apresentação','dias','sete;doze;vinte e cinco;trinta;quarenta e cinco;sessenta;noventa;cento e vinte','após a notificação'),
'it':('Termine di presentazione','giorni','sette;dodici;venticinque;trenta;quarantacinque;sessanta;novanta;centoventi','dopo la notifica'),
'de':('Einreichungsfrist','Tage','sieben;zwölf;fünfundzwanzig;dreißig;fünfundvierzig;sechzig;neunzig;hundertzwanzig','nach Bekanntgabe'),
'id':('Batas waktu pengajuan','hari','tujuh;dua belas;dua puluh lima;tiga puluh;empat puluh lima;enam puluh;sembilan puluh;seratus dua puluh','setelah pemberitahuan'),
'fi':('Hakuaika','päivää','seitsemän;kaksitoista;kaksikymmentäviisi;kolmekymmentä;neljäkymmentäviisi;kuusikymmentä;yhdeksänkymmentä;satakaksikymmentä','tiedoksiannosta')}
V=[7,12,25,30,45,60,90,120];D=[9,18,52,80,54,65,30,102]
F={'left':'{w} ({n})','right':'{n} ({w})','nbsp':'{w}\u00a0({n})','padded':'{w} ( {n} )','square':'{w} [{n}]','wide':'{w}（{n}）','break':'{n}\n({w})','colon':'{w} ({n})'}
# Last case: capitalized leading number after colon. Latin acronyms & punctuation are not digit anchors.
def cases():
 for i,(l,(label,unit,ws,lim)) in enumerate(K.items()):
  for j,w in enumerate(ws.split(';')):
   if i>=4 and j==i: continue
   k=list(F)[(i+j)%8];w=w.capitalize() if k=='colon' else w
   seq=f'{label}: '
   for cls,v in [('fault',D[j]),('twin',V[j])]:
    span=F[k].format(w=w,n=v);s=f'{seq}{span} {unit} {lim}.'
    yield dict(id=f'{l}.{j}',cls=cls,l=l,k=k,s=s,a=len(seq),b=len(seq)+len(span),pair=[V[j],v])
  # Well-formed references & separate cells. Last line is a genuine larger value, not a trailing small value.
  w=ws.split(';')[0]
  for k,s in [('section',f'§ 12 (3) — {label}: 30 {unit}.'),('row',f'(3) {label}: {w} {unit}.'),('cells',f'{label}: {w}\n(3) {label}: 25 {unit}.'),('ref',f'{label}: {w} {unit} (§ 12).'),('head',f'{label}: {w}. (3) {label}: 25 {unit}.'),('large',f'{label}: {ws.split(";")[-1]} (120) {unit}.')]:
   yield dict(id=f'{l}.{k}',cls='other',l=l,k=k,s=s)
if __name__=='__main__':
 from collections import Counter
 a=list(cases());assert len({d['s'] for d in a})==len(a)==168
 print(Counter(v['k'] for v in a if v['cls']=='fault'))
