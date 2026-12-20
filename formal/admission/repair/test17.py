from match17 import *
from copy import deepcopy
from read17 import read
allrows=list(batch());need(allrows==list(load('match17.gz')),'replay');qs=list(load('records17.gz'));ys=[x for x in allrows if x['status']=='propose literal'];print('proposals',len(ys),'distinct',len({x['origin']for x in ys}))
def fails(fn,msg):
 try:fn()
 except Reject as e:need(str(e)==msg,str(e));return
 raise ValueError('should fail: '+msg)
x=qs[19];q=x['question'];w=Window(q['doc']);out={'reported':False};joint(w,q,out);need(out['status']=='propose literal','clean');t=deepcopy(x);t['question']['rules']['rows'][0][0]+=1
fails(lambda:receipt(t),'receipt');fails(lambda:joint(w,t['question'],out),'shape');fails(lambda:joint(w,q,{'reported':True}),'reported');fails(lambda:anchor(w.d,w.b+b' '),'whole hash');fails(lambda:joint(Window(qs[22]['question']['doc']),qs[22]['question'],{'reported':True}),'inversion / possible clock wrap');t=deepcopy(qs[320]['question']);t['rules']['b'][0][1]+=1;fails(lambda:limits(t,320,{'reported':True}),'comparison');
def scan(t):return [f['value']for f in read(dict(key=H(t.encode()),text=t))['fields']if f['role']=='band']
a='21 a 90 dias';p,=scan(a);need(p['right']['n']==90 and p['right']['unit']=='day','control');need(scan('  '+a)[0]['left']['n']==21,'layout');need(scan(a.replace('90','91'))[0]['right']['n']==91,'digit');need(not scan(a.replace(' a ',' ? ')),'separator');need(not scan('21 anos a 90 dias')[0]['same'],'conflict');need(scan(a.replace('dias','anos'))[0]['right']['unit']=='year','unit')
print('2 clean, 1 layout, 4 scanner changes, 6 rejections OK')
