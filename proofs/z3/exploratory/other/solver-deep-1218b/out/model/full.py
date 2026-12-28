# proof-id: pf-b2d3a55d15b0
"""Germany, works council elected by lists: the two cases of replay.py meet the other conditions of the election rules.
Text: Works Constitution Act 7, 8, 9, 14(4) (one twentieth of the electors must support a list), 14a(5), 16(1); Election Regulation 6(2) (twice as many names as seats),
11 (one mark on one list), 14, 15. Encoded: the whole establishment as sets of people: electors, lists, supporters, board, ballots.
Assumed: papers, notices and time limits are in order; the shortened procedure was not agreed.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[5] / 'lib'))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from claim import done, equal
from replay import NAMES, after, elected


def election(votes, minority, order, electors=101, few=13, supporters=6):
    staff = set(range(electors)); person = {p: i for i, p in enumerate(NAMES)}; sex = {person[p] for p in minority}; sex |= set(sorted(staff - set(person.values()))[:few - len(sex)])
    lists = {l: [person[p] for p in NAMES if p[0] == l] for l in 'AB'}; support = {'A': set(range(supporters)), 'B': set(range(supporters, 2 * supporters))}
    ballots = {i: 'A' if i < votes['A'] else 'B' for i in range(sum(votes.values()))}; board = {0, 1, min(sex)}
    rules = {'seven seats': 101 <= len(staff) <= 200, 'minority': len(sex) == few and 2 * few < electors, 'names': all(len(set(x)) >= 14 for x in lists.values()) and not set(lists['A']) & set(lists['B']),
             'support': all(20 * len(s) >= electors for s in support.values()) and not support['A'] & support['B'], 'board of three with both sexes': len(board) == 3 and bool(board & sex) and bool(board - sex),
             'ballots': set(ballots) <= staff and {l: list(ballots.values()).count(l) for l in 'AB'} == votes}
    return [k for k, ok in rules.items() if not ok], [len(s) for s in after(elected(votes, minority), order, minority)]


equal('case 1: conditions not met; seats filled', election({'A': 2, 'B': 15}, {('B', 14)}, [('B', 14), ('B', 3)]), ([], [7, 6, 6]))
equal('case 2: conditions not met; seats filled', election({'A': 7, 'B': 9}, {('A', 4), ('A', 12), ('A', 14), ('B', 10), ('B', 14)}, [('A', 1), ('B', 10)]), ([], [7, 7, 7]))
equal('with five supporters of 101 the lists would not count', election({'A': 2, 'B': 15}, {('B', 14)}, [], supporters=5)[0], ['support'], control=True)
equal('with 100 electors there would not be seven seats', election({'A': 2, 'B': 15}, {('B', 14)}, [], electors=100)[0], ['seven seats'], control=True)
done()
