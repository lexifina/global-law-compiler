from surface23 import *
def test(t):
 r=read(t.encode());a=[]
 for f in r['fields']:
  if f['role']=='reference':
   v=f['value'];a.append((v['label'],v['unit'],v['qualified']))
   assert t[f['start']:f['end']]==t.encode()[f['start_byte']:f['end_byte']].decode()
 return a
for tt,k in [('Article 1. À see Article 1.', 'article'),('À\n(1) see subsection (1).','child')]:
 t=tt[:-1];assert test(tt)==[('1',k,False)]
 assert test('\n'+tt)==test(tt)
 assert test(t+'(b).')==[('1',k,True)]
 assert not test(tt.replace('1','3',1))
 assert not test(t.replace('see','see-').replace('see- ','see-'))
 assert not test(t+' other 1.'.replace('other 1','(3) (2)')) if k=='child'else True
print('2 clean, 2 stable, 2 suffix changes, 5 rejections')
