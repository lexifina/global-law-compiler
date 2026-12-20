from surface28 import *
def refs(t):
 z=read(t.encode());out=[]
 for f in z['fields']:
  if f['role']=='reference':
   v=f['value'];out.append((v['label'],v['qualified']))
   assert t[f['start']:f['end']]==t.encode()[f['start_byte']:f['end_byte']].decode()
 return out
cases=['# Art. 3.\nsee article 3','# 3. Example\n reference to section 3','Heading.\n\n3. see regulation 3','3.—(1) see subsection (1).\n(2) text\n(3) see sub-section 3','Чл. 3.\n съгласно чл. 3','§3. see section 3','Art. 3º see art. 3']
for i,t in enumerate(cases):
 exp=([('1',False)]if i==3 else [])
 assert refs(t+'.')==exp+[('3',False)],(i,refs(t+'.'))
 assert refs('\n'+t+'.')==refs(t+'.')
 assert refs(t+' (a).')==exp+[('3',True)]
 assert refs(t+'e.')==refs(t+'-7.')==refs(t+'.4')==refs(t+' (iv)')==exp
assert not refs('3.\n(1) text\n(4) see subsection (4).')
assert not refs('Article 3.\nsection 3.')
assert not refs('3.\n(1) text\n(2) see subsection (1).')
print('7 clean, 7 stable, 7 changed, 31 holds')
