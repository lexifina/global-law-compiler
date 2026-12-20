# proof-id: pf-62c07b296c27
# Labelled seats 0..4, 5..9, 10..13. Each incumbent may back, oppose or stay away.
# A feasible winning coalition can be tested with every opponent present:
# absences only decrease attendance. No Z3 or shared transition code.
from itertools import combinations
seats=set(range(14))
def outcome(name,ok):
    print('PASS' if ok else 'FAIL',name)
    if not ok: raise SystemExit(1)
for size in range(10):
    total=winning=0
    for roster in combinations(seats,size):
        for count in range(size+1):
            for supporters in combinations(roster,count):
                total+=1
                if len(roster)>=9 and len(supporters)>=9: winning+=1
    outcome(f'{size} seated: {winning} winning coalitions / {total}',winning==(2002 if size==9 else 0))
# Build two histories with same category counts; mark original draw separately.
original={0,1,2,5,6,7,10,11}
later=seats-{2,4,7,9,11,13}
outcome('later eight not founders', later!=original and len(later)==8)
for roster in [original,later,later|{13}]:
    composition=[len(roster & set(group)) for group in [range(5),range(5,10),range(10,14)]]
    outcome('unanimous map category check '+str(composition), (min(composition)>=3)==(13 in roster))
