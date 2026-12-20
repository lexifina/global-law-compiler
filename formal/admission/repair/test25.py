from match25 import *
import copy
cases=0
def reject(q,w,r):
 try:confirm(q,w,r)
 except Reject:return
 raise RuntimeError('mutation passed')
def tokens(t):return [x['value']['pair']for x in lex(dict(text=t,key=H(t.encode())))['fields']if x['role']=='band']
for t in ('5 bis 9','5  bis 9','5 mm and at most 9 mm','5 à 9'):
 need(tokens(t)==[[5,9]],'clean');need(tokens('Å.\n'+t+' *')==[[5,9]],'stable')
need(tokens('5 mm and not at least 9 mm')==[]and tokens('5 9')==[]and tokens('5\nto 9')==[]and tokens('5 to 8')==[[5,8]],'change')
for r,q,w in run():
 if 'items'not in r:continue
 hit=r['hit'];t=confirm(q,w,hit);need(t['items']==r['items'],'replay');reject(q,w,not hit)
 v=copy.deepcopy(q);v['rules']['rows'][0][0]+=1;reject(v,w,hit);v=copy.deepcopy(q);v['domain'][1]+=1;reject(v,w,hit)
 v=copy.deepcopy(q);v['scope']=re.sub(r'(\d+):',lambda m:str(int(m[1])+1)+':',q['scope'],1);reject(v,w,hit)
 cases+=1
print(cases,'accepted x 4 changes rejected, 4 clean, 4 stable, 4 lexer changes OK')
