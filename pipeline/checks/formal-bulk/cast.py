import judgments as j,sys
h,k=sys.argv[1:];v=j.read(j.root/'review'/('h'+str(int(h))+'.votes'));assert k==v['type']
d=j.read(j.path(k));r=v['reject'];expected={'top'}|{x.split('|')[1] for x in d['samples']};assert expected==set(r),(expected,set(r));assert all(type(n)==int for l in r.values() for n in l);assert v['basis'] and not (j.root/'review'/(k+'.receipt')).exists()
j.encode(k,v['basis'],r)
