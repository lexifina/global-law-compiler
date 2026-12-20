"""Blind samples (decision: check 9). A fresh sample is a seeded draw of n >= 30 items per stratum
(check, node kind, language family; court for decision checks) that excludes every id already shown
to a reader or reserved by a pilot. A stratum passes at ceil(0.95 n) right (29/30) and never when
either reader calls an item wrong. Without verdicts a stratum is "pending", never a pass."""
import re
import hashlib, json, math

MIN_N = 30
RATE = 0.95

def _rank(seed, item_id):
    return hashlib.sha256(("%s\0%s" % (seed, item_id)).encode()).hexdigest()

def draw(items, n, seed, exclude=()):
    """items: iterable of (item_id, stratum tuple). Returns {stratum: [ids]} with n ids per stratum
    (fewer only when the stratum is too small, which then cannot pass). Order-free and reproducible:
    the ids with the lowest sha256(seed, id) are taken."""
    ex = set(exclude)
    by = {}
    for iid, st in items:
        if iid in ex:
            continue
        by.setdefault(tuple(st), set()).add(iid)
    return {st: sorted(ids, key=lambda i: _rank(seed, i))[:n] for st, ids in sorted(by.items())}

ID_OK = re.compile(r"[^\x00-\x20\x7f-\x9f\u2028\u2029]+")  # newline join is then unambiguous

def receipt(selection, seed):
    """A reservation receipt that discloses no gold: seed, per-stratum size and a hash of the ids."""
    out = {"seed": seed, "strata": []}
    for st, ids in sorted(selection.items()):
        if any(not isinstance(i, str) or not ID_OK.fullmatch(i) for i in ids) or len(set(ids)) != len(ids):
            raise ValueError("sample ids must be distinct and free of white space and control characters")
        h = hashlib.sha256("\n".join(sorted(ids)).encode()).hexdigest()
        out["strata"].append({"stratum": list(st), "n": len(ids), "ids_sha256": h})
    return out

def needed(n):
    return math.ceil(RATE * n)

def score(ids, verdicts):
    """verdicts: {item_id: [reader verdicts]} with values "right", "wrong" or "unsure".
    An item is right only when every reader says right; it is wrong when any reader says wrong."""
    if (not isinstance(ids, (list, tuple)) or any(not isinstance(i, str) or not i.strip() for i in ids)
            or len(set(ids)) != len(ids)):
        return {"state": "fail", "n": 0, "right": 0, "computed": False, "needed": needed(MIN_N)}
    n = len(ids)
    if n == 0 or not verdicts:
        return {"state": "pending", "n": n, "right": 0, "computed": False, "needed": needed(max(n, MIN_N))}
    if not isinstance(verdicts, dict):
        return {"state": "fail", "n": n, "right": 0, "computed": False, "needed": needed(max(n, MIN_N))}
    for i in ids:
        votes = verdicts.get(i)
        if votes is None or votes == []:
            continue
        if (not isinstance(votes, (list, tuple)) or len(votes) != 2
                or any(v not in ("right", "wrong", "unsure") for v in votes)):
            return {"state": "fail", "n": n, "right": 0, "computed": False, "needed": needed(max(n, MIN_N))}
    missing = [i for i in ids if not verdicts.get(i)]
    right = sum(1 for i in ids if verdicts.get(i) and all(v == "right" for v in verdicts[i]))
    wrong = sum(1 for i in ids if any(v == "wrong" for v in verdicts.get(i) or []))
    if missing:
        state = "pending"
    elif n < MIN_N:
        state = "fail"
    else:
        state = "pass" if right >= needed(n) else "fail"
    return {"state": state, "n": n, "right": right, "wrong": wrong, "missing": len(missing), "computed": True,
            "needed": needed(max(n, MIN_N))}

def load_exclusions(paths):
    """Ids already judged or reserved: one id per line, or JSON lines with an "id" field."""
    ex = set()
    for p in paths:
        with open(p, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                if line.startswith("{"):
                    ex.add(json.loads(line).get("id"))
                else:
                    ex.add(line)
    ex.discard(None)
    return ex
