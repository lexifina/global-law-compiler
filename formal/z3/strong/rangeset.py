from controls_extract import rows
import rows3 as n, collections,re
# Additional closed numeric ranges. Native connectors only, guard against non-count or mixed range.
loc={'fr':('de','à','personnes|habitants|électeurs|salariés|membres|sièges|agents|élèves|logements'), 'nl':('van','tot en met','leden|inwoners|werknemers'), 'it':('da','a','abitanti|dipendenti|lavoratori|elettori|persone|membri|alunni'),'es':('de','a','habitantes|trabajadores|empleados|electores|alumnos|personas|miembros|viviendas|plazas'),'de':('von','bis','Einwohner[n]?|Mitglieder[n]?|Arbeitnehmer[n]?|Beschäftigte[n]?'),'en':('from','to','employees|persons|members|inhabitants|electors|seats'),'pt':('de','a','habitantes|empregados|trabalhadores|eleitores|pessoas|membros|alunos|vereadores|servidores'), 'pl':('od','do','mieszkańców|pracowników|osób|członków'), 'ru':('от','до','человек[а]?|граждан|жителей|работников')}
formats={l:re.compile(a+r'\s+(\d{1,9})\s+'+b+r'\s+(\d{1,9})\s+(?:'+unit+')',re.I) for l,(a,b,unit) in loc.items()}
def cases():
 for l,cc,k,task,rs,q,tt in rows(['run3']):
  if k!='B' or l not in loc or task!='bands':continue
  for r,t,x in zip(rs,tt,q['links']):
   m=formats[l].fullmatch(t)
   if m and 0<int(m[1])<int(m[2]):yield l,cc,t,r,x[-2:],m
if __name__=='__main__':print(collections.Counter((l,c) for l,c,*_ in cases()))
