from pilot import *
changes=set(map(tuple,json.load(open('pilot+broad.changes'))));levs=collections.Counter(); un=collections.Counter();ok=collections.Counter();ntot=0;pt=collections.Counter();skips=collections.Counter();fus=sum(sum(mm['levels'].values()) for mm in man['units'] if (mm['part'],mm['unit']) in changes)
for part in ('pilot','broad'):
 for f in sorted((B/(part+'out')).glob('s*.json')):
  for x in json.load(open(f)):
   fault=x.get('fault'); un['fault']+=bool(fault);un['diff']+=bool(x['diff']);un['sig']+=x['sig']!=x['old']
   if (x['part'],x['unit']) in changes:continue
   for lv,l,r,n in x['counts']:
    if r: skips[r]+=n;continue
    ntot+=n;levs[lv]+=n
    for k in CHECKS:
     if part=='broad' and k not in ('na-04','na-11','nc-01','nc-07'):continue
     if applicable(k,x['cc'],l):ok[k]+=n
print('changed_frozen',fus,'meta',un,'levels',levs,'eligible',ntot,'excluded',skips,'per check',ok)
assert ntot+sum(skips.values())+fus==man['held']
