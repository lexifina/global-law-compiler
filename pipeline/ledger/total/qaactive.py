import duckdb,json,os,collections
D=duckdb.connect(config={'threads':1,'memory_limit':'550MB'});p='ledger/all.parquet';i=os.stat(p).st_ino;A=json.load(open('../total-climb/auditkeys'));K={k:(n,e,t)for n,k,e,t in A};assert len(K)==len(A);S={n:collections.Counter()for n in range(1,6)};issues=[]
for k,st,h,t in D.execute("select key,status,sha256(words),kind from 'ledger/all.parquet' where scope='law' and key in (select unnest(?))",[list(K)]).fetchall():
 n,e,f=K.pop(k);S[n][st]+=1
 if h!=e or f!=t:issues.append((k,n,'mismatch'))
 if st not in ('official','copy'):issues.append((k,n,st))
for k,(n,e,t)in K.items():S[n]['missing']+=1;issues.append((k,n,'missing'))
assert i==os.stat(p).st_ino;print(S);json.dump(issues,open('../total-climb/qamissing','w'))
