from verify import *
base=Path('BoundReview.lean').read_text().split('#assert_statement')[0]
def refusal(label,code,reason):
 t=subprocess.run(['lean','-j1','--stdin'],input=base+code+'\n',text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=50)
 need(t.returncode==1 and reason in t.stdout and t.stdout.count('error:')==1,t.stdout[:450]);print('refused',label,reason)
refusal('not used','theorem dead : True := trivial\n#assert_use dead via Week.sent and Week.correct and Held.week','no direct use')
refusal('impossible premise','theorem lawspecImpossible (p : False) : False := p\n#assert_use lawspecImpossible via Week.sent and Week.correct and Held.week','conditional application')
refusal('unused argument','theorem spare (_i : Nat) : True := trivial\n#assert_use spare via Week.sent and Week.correct and Held.week','conditional application')
refusal('wrong entry','#assert_entry Calendar.correct','foreign entry')
a=load()[0];need(a['mode']=='week','profile')
refusal('wrong dispatch',f'#assert_use Use.{ID(a)} via Week.sent and Week.correct and Held.cal','no direct use of Held.cal')
