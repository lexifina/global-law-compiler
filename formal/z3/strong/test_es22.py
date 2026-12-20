"""Synthetic compound tails; include regional spellings, unsupported units and three-digit traps."""
import pairs22 as p
cases=0
for tens,tail,unit,connector,hundreds in [
 ('veinte treinta cuarenta cincuenta sesenta setenta ochenta noventa','ocho','horas','y','cien ciento doscientos trescientos cuatrocientos quinientos seiscientos setecientos ochocientos novecientos'),
 ('vinte trinta corenta cincuenta sesenta setenta oitenta noventa','oito','horas','e','cen cento douscentos trescentos catrocentos cincocentos seiscentos setecentos oitocentos novecentos'),
 ('vint trenta quaranta cinquanta seixanta setanta vuitanta noranta','vuit','hores','i','cent dos-cents tres-cents quatre-cents cinc-cents sis-cents set-cents vuit-cents nou-cents'),
 ('hogei hogeita hogeita-hamar berrogei hirurogei laurogei','zortzi','ordu','eta','ehun berrehun hirurehun laurehun bostehun seiehun zazpiehun zortziehun bederatziehun'),
 ('vent trenta quaranta cinquanta seishanta setanta ueitanta noranta','ueit','ores','e','cent dus-cents tres-cents quate-cents cinc-cents sies-cents sèt-cents ueit-cents nau-cents'),
 ('venti trenta cuarenta cincuenta sesenta setenta ochenta noventa','ocho','hores','y','cien doscientos trescientos cuatrocientos quinientos seiscientos setecientos ochocientos novecientos'),
 ('vinte trinta quarenta cinquenta sessenta setenta oitenta noventa','oito','horas','e','cem cento duzentos trezentos quatrocentos quinhentos seiscentos setecentos oitocentos novecentos')]:
 for h in hundreds.split()+tens.split():
  for a in {h,h.removesuffix('os')+'as' if h.endswith('os') else h}:
   for link in [' ',' '+connector+' ','-'+connector+'-','\u00a0'+connector+'\u00a0','\t']:
    for b,u in [(tail,unit),('tres','días'),('oito','horas'),('cincuenta','horas'),('cincuenta','euros')]:
     for x in [b+' (48)', '48 ('+b+')',b+' (750)']:
      s='de '+a+link+x+' '+u
      assert not list(p.pairs(s)),s
      cases+=1
for s in ['de ocho (48) horas','de oito (48) horas','de cincuenta (48) horas']:
 assert len(list(p.pairs(s)))==2
print('synthetic compound negatives',cases,'and three isolated controls ok')
