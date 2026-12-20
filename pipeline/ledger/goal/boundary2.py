from temporal2 import check
s='The form must use the scale defined in Article 2.'
t='The scale runs from white to blue.'
w='This Act comes into force on 1 January 2021.'
a='Article 2 comes into force on 1 June 2021.'
r='Article 2 is repealed without replacement.'
def run(clauses):return [x['type'] for x in check([(str(k+1),c) for k,c in enumerate(clauses)])]
positive=[[s,t,w,a],[s,t,w,r]]
assert list(map(run,positive))==[['nb-07'],['nb-08']]
neg=[[s,t,w,a,e] for e in ['Until 1 June 2021, another scale applies.','Article 1 applies from 1 July 2021.','Article 2 comes into force on 1 May 2021.','The schedule expires on 1 January 2028.','The scale remains effective.']]
neg+=[[s,t,w,r,e] for e in ['Article 1 is repealed with effect from 1 January 2021.','Prior regulations continue in force.']]
neg+=[[s,t,w,x] for x in [a.replace('2021','2020'),a.replace('Article 2','Article 2(3)'),a.replace('Article 2','Article 2 of the Act'),a.replace('Article 2','Articles 2–4'),a.replace('1 June','31 February'),a.replace('1 June','1 January')]]
neg+=[[s,t,a],[s,t,w],['An explanatory example refers to Article 2.',t,w,a]]
for c in neg:assert not run(c),c
assert not check([('1',s),('2',t),('2',t),('3',w),('4',a)])
print('DEV positives 2; negatives',len(neg)+1)
