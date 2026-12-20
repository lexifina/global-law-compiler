from ledger26 import *
a=pack('ledger26');validate(a)
def reject(msg,i=None,**chg):
 if i is None:b=a[:-1]
 else:b=[(x|chg if x['id']==i else x)for x in a]
 try:validate(b)
 except Reject as e:need(str(e)==msg,str(e));return
 raise Reject('accepted')
reject('unit')
reject('route',next(iter(alias)),alias='other')
reject('route',next(iter(A)),review=None)
reject('route',next(iter(t.hold)),route='plain')
reject('default deny',next(iter(M)),credit=['L010'])
i=next(iter(kit));x=next(z for z in a if z['id']==i)
reject('coverage',i,detail={})
reject('reason',i,detail=x['detail']|{'L014':'ok'})
reject('mismatch',i,grade='excellent')
reject('source',i,packets=x['packets']|{'L014':'1'},detail={k:v for k,v in x['detail'].items() if k!='L014'})
print('original crosswalk accepted; 9 injected errors rejected')
