from f53 import *
def build():
 packet=(g/'PacketF.lean').read_text();proof=(g/'FrontProof.lean').read_text();base=proof.split('end RuleSpan')[0]
 definitions=''
 for fn,sig,term in [('frontier','List Piece → Nat → Nat → List Hit','fun _ _ _ => []'),('raw','List Piece → Nat → Nat → List Hit','fun xs _ _ => emit origin xs'),('startOf','Nat → Nat → Hit → List Hit → Nat','fun _ _ _ _ => 0'),('stopAt','Nat → Nat → Nat → List Hit → Nat','fun _ _ _ _ => 0'),('invalidate','List Piece → List Nat → List Piece','fun _ _ => []'),('affected','List Piece → List Nat → List Hit','fun _ _ => []')]:
  base+=f'opaque hid{fn} : {sig}\n';definitions+=f'def wrong{fn} : {sig} := {term}\n'
 base+=definitions;alt='import AppsF\nnamespace Hostile\nopen RuleSpan Streams\n'+definitions;seg={}
 for i,mod in enumerate('frontier frontier raw raw frontier startOf stopAt invalidate affected startOf'.split(),1):
  k='%02d'%i;D=packet.split('def F'+k)[1].split('\n\n')[0].split('\nend RuleSpan')[0];T=proof.split('theorem front'+k)[1].split('\n\n')[0].split('\nend RuleSpan')[0]
  for damage in ['hid','wrong']:
   decl='def '+damage+k+D.replace('frontier' if mod=='raw'else mod,damage+mod)+'\n'
   if damage=='wrong':alt+=decl
   base+=decl;lo=len(base.splitlines())+1;base+=f'theorem fail{damage}{k}'+T.replace(': F'+k,': '+damage+k)+'\n';seg[damage+k]=lo,len(base.splitlines())
 alt+=(R/'dropF.txt').read_text();return base+'end RuleSpan\n',seg,alt+'end Hostile\n'
if __name__=='__main__':
 a,b,c=build();(g/'Sab.lean').write_text(a);(g/'Twins.lean').write_text(c);print(b)
