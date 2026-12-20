from v48 import *
def build():
 packet=(g/'PacketV.lean').read_text(); proof=(g/'MaskProof.lean').read_text();base=proof.split('end RuleSpan')[0]
 definitions=''
 for fn,sig,term in [('mask','List Nat → Cursor → List Piece → List Piece','fun _ _ ps => ps'),('affected','List Piece → List Nat → List Hit','fun _ _ => []'),('lost','List Piece → List Nat → Nat','fun _ ls => ls.length'),('invalidate','List Piece → List Nat → List Piece','fun ps _ => ps'),('dropPositive','List Piece → Nat → Nat → List Nat','fun _ _ _ => []')]:
  base+=f'opaque hid{fn} : {sig}\n';definitions+=f'def wrong{fn} : {sig} := {term}\n'
 base+=definitions;alt='import AppsV\nnamespace Hostile\nopen RuleSpan Streams\n'+definitions;seg={}
 for i,mod in enumerate('mask affected affected affected affected lost affected invalidate dropPositive dropPositive'.split(),1):
  k='%02d'%i;D=packet.split('def M'+k)[1].split('\n\n')[0].split('\nend RuleSpan')[0];T=proof.split('theorem mask'+k)[1].split('\n\n')[0].split('\nend RuleSpan')[0]
  for damage in ['hid','wrong']:
   decl='def '+damage+k+D.replace(mod,damage+mod)+'\n'
   if damage=='wrong':alt+=decl
   base+=decl;lo=len(base.splitlines())+1;base+=f'theorem fail{damage}{k}'+T.replace(': M'+k,': '+damage+k)+'\n';seg[damage+k]=lo,len(base.splitlines())
 tail=(R/'rs/Twins.lean').read_text().split('set_option maxRecDepth')[1].split('-- Enter both')[0];alt+='set_option maxRecDepth'+tail+(R/'dropV.txt').read_text();return base+'end RuleSpan\n',seg,alt+'end Hostile\n'
if __name__=='__main__':
 a,b,c=build();(g/'Sab.lean').write_text(a);(g/'Twins.lean').write_text(c);print(b)
