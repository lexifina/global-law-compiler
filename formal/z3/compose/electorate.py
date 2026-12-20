"""Hypothetical populations only. Structural design written before solver results.
Each tuple: region, district (or one whole region if none), specialty, sex, available.
"""
def make(D):
 rows=[]
 for r,(x,y),ds in zip(D['names'],[(16,16),(20,20),(20,24)],D['districts']):
  for i,d in enumerate(ds):
   for a,b,c in [('X','F',x),('Y','M',y)]:
    rows.append((r,d,a,b,c//len(ds)+int(i<c%len(ds))))
 # no local units in Madeira. 9 island delegations assumed for Açores.
 rows.append((D['names'][3],None,'Y','M',12))
 for i in range(9):rows.append((D['names'][4],f'island-{i+1}','X','M',2 if i<7 else 1))
 return rows
