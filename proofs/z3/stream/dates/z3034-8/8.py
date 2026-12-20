# proof-id: pf-e1316fa5abd8
"""RO OUG 57/2019; after 2020, ordinary first ceremony, not a rerun.
Exact full quotations, keys and byte ranges in prereg/8{,-context,-chair}.md.
Search for absence of express progress predicates, NOT a ban on discretion.
"""
import sys,z3 as z
seed=int(sys.argv[1]); print(z.get_version_string(),seed)
s=z.Solver(); s.set(random_seed=seed)
n,v,o,t=z.Ints('members validated sworn threshold')
# 112(1) '1. până la 1.500, inclusiv 9'; facts: all validated, all called.
s.add(n==9,v==n)
# 116(1) 'numărul mandatelor de consilier local, validate, este mai mare decât
# primul număr natural strict mai mare decât jumătate din numărul membrilor'
s.add(t==n/2+1,v>t)
# 113(2) 'o ședință privind ceremonia de constituire'; 116(4) chair and two
# assistants present. Restrict to at least three attendees, all take valid oaths
# per 116(5) 'depun jurământul prevăzut la art. 117'. Others merely absent:
# 116(7) 'consilierii locali validați care au absentat de la prima ședință'.
s.add(o>=3,o<=v)
# 116(6) 'este mai mic decât primul număr natural strict mai mare decât jumătate'
recall=o<t
# 118(1) 'este mai mare decât primul număr natural strict mai mare decât jumătate'
formed=o>t
# No refusal, no later sitting yet and no (8) 'absenței pentru motive temeinice'.
# 116(9) 'nu depune jurământul nici în cea de a doua ședință ... ori în
# condițiile prevăzute la alin. (8) sau care refuză să depună jurământul'
refused,miss2,miss8=z.Ints('refused missedSecond missedException')
s.add(refused==0,miss2==0,miss8==0)
# Generous upper bound including all potential alternates AND vacancies:
# 119(1) 'nu este validat' or 'este considerat demisionat de drept'; 116(10)
# 'nu au fost validate sau care sunt considerați demisionați de drept'.
# Even grant an 118(4) failure order and waive timing and lack-of-alternates
# barriers. 120(1) still says 'pentru locurile consilierilor locali declarate
# vacante potrivit art. 116 alin. (10)'. No independent losses in this case.
potential=n-v+refused+miss2+miss8

def check(label,condition,expected):
    s.push();s.add(condition);r=s.check(); print(label,r,end=' ')
    if r==z.sat:
        m=s.model();print([str(m.eval(x)) for x in (n,v,t,o,recall,formed,potential)])
    else: print()
    s.pop();assert r==expected

gap=z.And(z.Not(recall),z.Not(formed),potential==0)
check('gap',gap,z.sat)
check('different_count',z.And(gap,o!=5),z.unsat)
for i in [4,6]:check('control',o==i,z.sat)
# Delete 'primul număr natural strict mai mare decât' ONLY from 118(1),
# leaving 'este mai mare decât jumătate'. Use doubled integers, not rounding.
check('deletion_gap',z.And(z.Not(recall),z.Not(2*o>n),potential==0),z.unsat)
