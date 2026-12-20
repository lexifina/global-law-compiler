import sys
sys.path.insert(0,'modules')
import judicial as j
for k in ('nb-03','nb-06'):
 for n in range(40):
  intro='Der Wortlaut des § '+str(n+1)+' beruht auf einem Redaktionsversehen des Gesetzgebers. '
  clause=('Mit dem Begriff Gläubiger ist der Schuldner gemeint.' if k=='nb-03' else 'Bei der Neufassung wurde die Voraussetzung nicht mehr übernommen.')
  hit=intro+clause;clean=hit.replace('auf einem','auf keinem')
  for t,y in [(hit,True),(clean,False)]:
   rows=[(a,b) for tag,a,b,_,_ in j.more(t) if tag==k];assert bool(rows)==y,(rows,t)
   for a,b in rows:assert t[a:b]=='Redaktionsversehen'
   if y:assert j.fast['de'].search(t.encode())
 print(k,'40 planted, 40 negative, offsets passed')
