# proof-id: pf-5d0c3e9a7b41
"""Czech Republic, Act 247/1995 sections 48 to 51: every number of votes that can backfire, with no limit on the search.
Text, data and encoding: see cz_alloc.py. Asked, for every list in the count and every region: the list loses any of its votes there, takes any number of
votes there from any other list, or gains any number up to the valid votes of the region (more people than that did not stay at home: turnout was above one half
everywhere, an assumption about the figures, not part of the data file). So nothing is left out below 4,308 votes or above, and 2025 has an answer too.
The rounding of section 50 makes the answer jump back and forth, so the set is computed number by number, in columns.
Found: in 2021 ANO loses a seat by more votes in six regions, for 52,445 numbers of votes in all, the smallest 4,308; in 2025 no number of votes backfires.
Every draw by lot, and a sample of the other results, is computed again by cz_alloc.py; both must agree. Needs numpy.
"""
import random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'lib'))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
from claim import done, equal
from cz_alloc import *

BIG = 1 << 24                                            # above every count of votes


def halves(a, b): return (2 * a + b) // (2 * b)


def column(votes, coalition, reading, i, p, sign, giver, d):
    """Seats of list p for each number of votes in the column d; -1 where a lot, or two equal figures, may decide."""
    names = list(votes[0]); nation = {q: sum(v.get(q, 0) for v in votes) for q in names}; here = {q: np.full(len(d), votes[i].get(q, 0)) for q in names}; land = {q: np.full(len(d), nation[q]) for q in names}
    here[p] = here[p] + sign * d; land[p] = land[p] + sign * d; valid = [np.full(len(d), sum(v.values())) for v in votes]
    if giver: here[giver] = here[giver] - d; land[giver] = land[giver] - d
    else: valid[i] = valid[i] + sign * d
    total = sum(valid); out = np.full(len(d), -1); code = sum((100 * land[q] >= (5, 5, 8, 11)[min(coalition.get(q, 1), 3)] * total).astype(np.int64) << n for n, q in enumerate(names))
    # section 48
    number = halves(total, 200); v = np.stack(valid); seats, rest = v // number, v % number; left = 200 - seats.sum(0); order = np.sort(rest, 0)[::-1]; at = np.arange(len(d))
    unsure = (left < 0) | (left >= len(votes)); left_ = np.clip(left, 0, len(votes) - 1); unsure |= (left_ > 0) & (order[left_ - 1, at] == order[left_, at])
    seats = seats + ((left_ > 0) & (rest >= order[left_ - 1, at]))
    for c in np.unique(code):
        lists = tuple(q for n, q in enumerate(names) if c >> n & 1); w = np.flatnonzero(code == c)
        if len(lists) < 2: continue
        out[w] = np.where(unsure[w], -1, part(votes, lists, reading, i, p, [here[q][w] for q in lists], [land[q][w] for q in lists], seats[:, w]))
    return out


def part(votes, lists, reading, i, p, here, land, seats):
    n = seats.shape[1]; unsure = np.zeros(n, bool); won = np.zeros((len(lists), n), np.int64); unused = np.zeros((len(lists), n), np.int64)
    for j in range(len(votes)):                          # the regions whose votes stay: a table by number of seats
        if j == i: continue
        low, high = int(seats[j].min()), int(seats[j].max()); tab = np.array([first_round(votes[j], s, lists, reading) for s in range(low, high + 1)])
        won += tab[seats[j] - low, :, 1].T; unused += tab[seats[j] - low, :, 2].T
    # section 50 in region i
    v = np.stack(here); number = halves(v.sum(0), seats[i] + 2); got, rest = v // number, v % number; mine = rest.copy(); over = got.sum(0) - seats[i]
    while (go := np.flatnonzero(over > 0)).size:
        key = np.where(got[:, go] > 0, rest[:, go] * BIG + v[:, go], np.iinfo(np.int64).max); low = np.sort(key, 0); unsure[go] |= low[0] == low[1]
        k = key.argmin(0); got[k, go] -= 1; rest[k, go] += number[go]; over[go] -= 1
        if reading == 1: mine[k, go] += number[go]
    won += got; unused += mine; nation = np.stack(land); unused = np.where(won > 0, unused, nation)
    # section 51
    left = 200 - won.sum(0); unsure |= left < 0; go = np.flatnonzero(left > 0); u = unused[:, go]; l = left[go]; number = halves(u.sum(0), l + 1); more, rem = u // number, u % number; miss = l - more.sum(0)
    at = np.arange(len(go)); up = np.flatnonzero(miss > 0); key = rem * BIG + u; order = np.sort(key, 0)[::-1]; m = np.minimum(miss, len(lists))
    unsure[go[up]] |= (m[up] < len(lists)) & (order[m[up] - 1, up] == order[np.minimum(m[up], len(lists) - 1), up])
    more[:, up] += key[:, up] >= order[m[up] - 1, up]
    down = np.flatnonzero(miss < 0); unsure[go[down]] |= miss[down] < -1
    if down.size:
        key = np.where(more[:, down] > 0, rem[:, down] * BIG + nation[:, go[down]], np.iinfo(np.int64).max); low = np.sort(key, 0); unsure[go[down]] |= low[0] == low[1]; more[key.argmin(0), down] -= 1
    won[:, go] += more
    if p not in lists: return np.zeros(n, np.int64)
    return np.where(unsure, -1, won[lists.index(p)])


def slow(votes, coalition, reading, i, p, sign, giver, d):
    try: return allocate(changed(votes, i, p, sign * d, giver), coalition, reading)[0].get(p, 0)
    except Lot: return None


def every(year, reading, limit=None, step=25000):
    """All numbers that backfire, by (region, list, direction, giver); how many results were asked, and how many a lot decides."""
    votes = load(year)[0]; votes = [{q: v.get(q, 0) for q in sorted({q for v in votes for q in v})} for v in votes]; base = allocate(votes, COALITION[year], reading)[0]; hits = {}; asked = lots = 0; pick = random.Random(5)
    for i, v in enumerate(votes):
        for p in base:
            for sign, giver, last in [(1, None, sum(v.values())), (-1, None, v[p])] + [(1, q, v[q]) for q in v if q != p]:
                last = min(last, limit or last); bad = []
                for a in range(1, last + 1, step):
                    d = np.arange(a, min(a + step, last + 1)); s = column(votes, COALITION[year], reading, i, p, sign, giver, d); asked += len(d)
                    for k in np.flatnonzero(s < 0):
                        t = slow(votes, COALITION[year], reading, i, p, sign, giver, int(d[k])); s[k] = base[p] if t is None else t; lots += t is None
                    k = pick.randrange(len(d)); t = slow(votes, COALITION[year], reading, i, p, sign, giver, int(d[k]))
                    if t is not None and t != s[k]: raise SystemExit(f'the two computations differ: {i, p, sign, giver, int(d[k])}: {t}, {s[k]}')
                    bad.append(d[sign * (s - base[p]) < 0])
                if len(bad := np.concatenate(bad) if bad else np.array([])): hits[i, p, sign, giver] = bad
    return hits, asked, lots


def ends(hits): return {k: (int(b[0]), int(b[-1]), len(b)) for k, b in hits.items()}


if __name__ == '__main__':
    more = {(0, 20, 1, None): (4308, 17029, 12718), (9, 20, 1, None): (4846, 34241, 14300), (6, 20, 1, None): (6655, 10312, 3658), (10, 20, 1, None): (7593, 18739, 11147),
            (11, 20, 1, None): (11012, 15536, 4525), (5, 20, 1, None): (12590, 18693, 6097)}
    if '2025' in sys.argv:                               # about eight minutes; every number, both readings
        for reading in (1, 2): equal(f'2025, reading {reading}: numbers of votes that backfire, among 67,460,604 changed results', every(2025, reading), ({}, 67460604, 1262))
        equal('the same search finds the known case of 2021', (0, 20, 1, None) in every(2021, 1, 4308)[0], True, control=True)
        done(); sys.exit()
    hits, asked, lots = every(2021, 1)
    equal('2021: 43,000,720 changed results, 948 of them decided by lot', (asked, lots), (43000720, 948))
    equal('six regions where more votes for ANO cost it a seat: smallest number, largest, how many', ends(hits), more)
    equal('no list ever gains by losing votes, or loses by taking them from another list', {k[2:] for k in hits}, {(1, None)})
    equal('2025: none up to 20,000 (all numbers: cz_every.py 2025)', every(2025, 1, 20000)[0], {})
    votes = load(2021)[0]; votes = [{q: v.get(q, 0) for q in sorted({q for v in votes for q in v})} for v in votes]; d = np.array([4306, 4308])
    equal('planted fault: a seat too many in the base would be seen', bool((column(votes, COALITION[2021], 1, 0, ANO, 1, None, d) < 73).all()), True, control=True)
    done()
