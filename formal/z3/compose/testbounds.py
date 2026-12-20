# Synthetic sectioned forms from the counter-examples. A ceiling of 18
# reachable at 18, impossible quorum of 19. No partial numeric readings.
from run import solve
phrases=['at least 6 but no more than 12 other persons','not less than 6 nor more than 12 other persons','at least 6 up to a maximum of 12 other persons','not fewer than 6 and no more than 12 other persons','not less than 6 other persons but not more than 12']
for v in phrases+['at least 6 other persons as needed, and subject to a maximum of 12','at least 6 other persons to a limit of 12']:
 for k in [18,19]:
  a=dict(lang='en',title='Test',pp=[dict(prov_id='sec:7',text='The Council consists of the following members: (a) a Chairperson; (b) a Deputy Chairperson; (c) the Principal; (d) 3 representatives; and (e) '+v+' as the Minister may determine.'),dict(prov_id='sec:31',text=f'The quorum at every meeting of the Council is {k} members. In the event of an equality of votes the chairperson shall have a second or casting vote.')])
  p,z,_,_=solve(a)
  if v not in phrases:assert not z,v;continue
  assert [r['positive']['result'] for r in z]==(['sat']*3 if k==18 else ['unsat']*3),v
  assert [r['question'].kind for r in z if r['signal']]==([] if k==18 else ['cross'])
print('OK 10 ranged, 4 abstentions')
