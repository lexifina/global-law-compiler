from score14 import load,verify,project,deepcopy
cases=[]
def rejected(name,f):
 try:f()
 except (AssertionError,KeyError):cases.append(name);return
 raise AssertionError(name)
o,x,e=load();i=x[0]['id'];c=o['cases'][i];k=next(iter(c['signs']));t=c['calls'][k]
def test(name,fn):
 a,b,d=deepcopy((o,x,e));fn(a,b,d);rejected(name,lambda:verify(a,b,d))
test('missing',lambda a,b,d:b.pop())
test('reorder',lambda a,b,d:b.reverse())
test('foreign_key',lambda a,b,d:d[0].update(id=d[1]['id']))
test('dependencies',lambda a,b,d:a.update(observer='0'*64))
test('invent',lambda a,b,d:a['cases'][i]['calls'].update(fake='fake'))
test('drop',lambda a,b,d:a['cases'][i]['signs'].pop(k))
test('cast',lambda a,b,d:a['lean'].update({t:int(c['signs'][k])}))
test('sign',lambda a,b,d:a['cases'][i]['signs'].update({k:not c['signs'][k]}))
test('solver',lambda a,b,d:a['solver'].popitem())
test('prediction',lambda a,b,d:d[0]['expect'].update({k:not c['signs'][k]}))
for j,v in enumerate(('1)\n2.','(a))','1x\n2x','ℌ','12 NO 1900','1.\n2.\n3.')):rejected('malformed'+str(j),lambda:project(v))
print('rejected',len(cases),*cases)
