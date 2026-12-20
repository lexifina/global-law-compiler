from prose import ordinary
from schedule import *

def extract(a):
 p=Program(a);broken=[];sheet=set(a.get('schedule',[]))
 def reject(c,s):broken.append(p.unknown(p.span(c),s))
 if sheet and (not sheet<=p.text.keys() or len(sheet)!=len(a['schedule'])):
  p.drop['schedule manifest']+=1
  if p.text:reject(next(iter(p.text)),'schedule manifest')
 if sheet and (a.get('in_force_from') or a.get('in_force_to')) and a.get('independent_schedule') is not True:
  if p.text:reject(next(iter(p.text)),'host temporal scope unsupported on a schedule')
 for row in a['pp']:
  c=row['prov_id']
  if c in sheet:
   if row.get('in_force_from') or row.get('in_force_to') or ('act_id' in row and row['act_id']!=a.get('act_id')):reject(c,'nonlocal identity or implicit temporal scope')
   try:schedule(p,c)
   except (KeyError,ValueError):reject(c,'unparsed schedule')
 ordinary(p,[v for v in a['pp'] if v['prov_id'] not in sheet])
 p.finalize();finish(p,broken);return p
