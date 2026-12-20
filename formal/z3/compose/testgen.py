from run import *
for text in ['other than','or','who is not','who is']:
 for name in ['member','visitor']:
  a={'lang':'en','pp':[dict(prov_id='2',text='“holder” means a member who is appointed; “member” means a citizen; “visitor” means a member who is designated;'),dict(prov_id='8',text='A holder '+text+' a '+name+' shall report.') ]}
  p,rows,*_=solve(a);print(text,name,[(w['question'].kind,w['signal'])for w in rows]);assert rows and sum(w['signal']for w in rows)==(name=='member')
def long(chain):
 a={'lang':'en','pp':[dict(prov_id='A',text='“manager” means a holder who is employed;'),dict(prov_id='B',text=chain),dict(prov_id='C',text='A manager other than a member shall report.')]}
 return solve(a)
c='“holder” means a member who is appointed; “member” means a citizen;'
p,rs,*_=long(c);assert len(rs)==1;z=rs[0];assert z['signal'] and len(z['question'].remove)==2 and len(z['positive']['core'])>=4
for v in [c.replace('citizen','manager'),c+c,c.replace('a member','a Member')]:assert not long(v)[1]
print('2 edge, 3 clauses; cycles, ambiguity, case gates OK')
