from parse import *
fixture='''A single hypothetical event under each domestic text together with the treaty text. Assume both in force and applicable there without reservations. Normal law. An adult citizen, not an enemy alien, is lawfully arrested without warrant on an ordinary minor, noncapital criminal charge on reasonable suspicion of having committed it. Arrest at noon ordinary Monday; continuous lawful police custody for prosecution with grounds for continued detention, no release, extension, court order, request, challenge, emergency, holiday, special offence, military or preventive regime. Focus on first personal presentation to a sitting judge of the competent court empowered to decide detention, also serving as nearest magistrate. Same location as arrest, no travel, ordinary court hours Monday, Tuesday and Wednesday at noon. Consider integer elapsed hours from arrest. Compare only the explicit timing tests on that common act, not procedure or all possible ways of compliance. Speed words are retained, never presumed to mean any fixed hours.'''
question='''Conditional on the above, treating a personal right to be brought as requiring presentation, and both clocks as starting on arrest, compare two constraints on hours. Consider illustrative cutoff models only: a qualitative speed test, if present, can admit any initial segment [0,s] of nonnegative integer hours; no claim any particular cutoff is legally correct. Delay here abstracts from scheduling and all other compliance duties. Is there a common time? Must every time passing one test pass the other? Check both directions as the two speed parameters vary independently, and if they agree. A failed deduction does not show permission or breach.'''
def brief(v):
 h=v['time'];return f"{v['id']} ({v['why']}): presentation to {v['audienceText']}; "+(f'inclusive maximum {h} hours' if type(h)==int else 'no printed hour maximum here')+('; plus speed test: '+v['speed'] if v['prompt'] else '; no additional production speed test in this clause')+'.'
def pack():
 data=read();drafts=[translate(p) for p in data];a,*rest=drafts
 pairs=[dict(fixture=fixture,question=question,left=a,right=b,readback=[brief(a),brief(b)]) for b in rest if b['code']=='Y' and type(b['time'])==int]
 cards=[fixture,question,brief(a)]+[p['readback'][1] for p in pairs]; keys=[v['right']['id'] for v in pairs]+[a['id']]
 for p in data:
  if p['id'] in keys: cards.append('### '+p['id']+' ('+p['ref']['cc']+')\n'+p['text'])
 return {'locks':json.dumps(dict(drafts=drafts,pairs=pairs),ensure_ascii=False,sort_keys=True).encode(),'review':'\n\n'.join(cards).encode()}
if __name__=='__main__':
 t=time.process_time()
 for k,b in pack().items():
  print(k,len(b),sha(b));P(k).open('xb').write(b)
 print(time.process_time()-t)
