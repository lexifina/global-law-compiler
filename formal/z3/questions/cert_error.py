from cert_curves import *
for k,c,n,r in samples():
 if k!='feasibility' or not ((n==16 and c=='conflict') or (n==3 and c=='pigeon')):continue
 while os.getloadavg()[0]>=88:time.sleep(10)
 th,args=extra(T[k]['op'],r);src=pre+f'#reduce bitOf ({th} {args})\n'
 with tempfile.TemporaryDirectory(dir=root) as td:
  p=Path(td)/'Solve.lean';p.write_text(src);txt,s=run(p,10);print(k,c,n,s,txt[:400],flush=True)
