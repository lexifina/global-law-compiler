from match27 import *
import copy
cases=0
def reject(q,w,r):
 try:confirm(q,w,r)
 except Reject:return
 raise RuntimeError('mutation passed')
def tokens(t):return [x['value']['n']for x in lex(dict(text=t,key=H(t.encode())))['fields']]
for t,z,s in [('5 bis 9',[5,9],'5 bis 10'),('dieciocho',[18],'diecisiete'),('two hundred and five',[2,100,5,200,205,105],'two hundred and six'),('5 à 9',[5,9],'25 à 9')]:
 need(tokens(t)==z,'clean');need(tokens('Å.\n'+t+' *')==z,'stable');need(tokens(s)!=z,'change')
for r,q,w in run():
 if 'items'not in r:continue
 hit=r['hit'];t=confirm(q,w,hit);need(t['items']==r['items'],'replay');reject(q,w,not hit)
 v=copy.deepcopy(q);v['rules']['rows'][0][0]+=1;reject(v,w,hit);v=copy.deepcopy(q);v['domain'][1]+=1;reject(v,w,hit)
 v=copy.deepcopy(q);v['scope']=re.sub(r'(\d+):',lambda m:str(int(m[1])+1)+':',q['scope'],1);reject(v,w,hit)
 cases+=1
print(cases,'accepted x 4 changes rejected, 4 clean, 4 stable, 4 lexer changes OK')
