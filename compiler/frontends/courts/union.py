"""Union check over the per-court key registries (FLAG-70336, FLAG-70340).

Each court is built against its own registry (bulk.py --registry, one writer per court), and a key is
written from the registry serial alone, so the same bare work or expression key can be minted in two
courts. This check reads every court's registry and binding file and reports, without changing anything:
  reused    a (kind, key) bound to decisions in more than one court (issuer);
  masked    a key retired in one court that is bound live in another (a tombstone would hide it);
  local     per-court counts (mints, bindings, retirements).
It fails closed: ok is False when any bare key is not unique across the union. Read only."""
import argparse, json, os, sys
from collections import defaultdict


def _rows(path):
    with open(path, "rb") as f:
        for line in f:
            if line.strip():
                yield json.loads(line)


def read_court(regpath):
    mints, retired = {}, set()
    for r in _rows(regpath):
        if r.get("op") == "mint":
            mints[r["key"]] = r.get("kind")
        elif r.get("op") == "retire":
            retired.add(r["key"])
    bound = {}
    bpath = regpath + ".bind.jsonl"
    if os.path.exists(bpath):
        for b in _rows(bpath):
            bound[b["work"]] = b["decision"]
            bound[b["expression"]] = b["decision"]
    return mints, retired, bound


def union(registries, examples=5):
    """registries: {issuer: registry path}. Returns the report dict."""
    owners = defaultdict(list)       # key -> [(issuer, decision)]
    retired_in = defaultdict(list)   # key -> [issuer]
    local = {}
    for issuer in sorted(registries):
        mints, retired, bound = read_court(registries[issuer])
        local[issuer] = dict(mints=len(mints), bound_keys=len(bound), retired=len(retired))
        for k, d in bound.items():
            owners[k].append((issuer, d))
        for k in retired:
            retired_in[k].append(issuer)
    reused = {k: v for k, v in owners.items() if len({i for i, _ in v}) > 1}
    masked = {k: (retired_in[k], [i for i, _ in owners[k] if i not in retired_in[k]])
              for k in retired_in if any(i not in retired_in[k] for i, _ in owners.get(k, []))}
    return dict(ok=not reused and not masked, issuers=len(registries), keys_bound=len(owners),
                reused=len(reused), masked=len(masked), local=local,
                reused_examples=[[k] + [list(x) for x in v[:3]] for k, v in sorted(reused.items())[:examples]],
                masked_examples=[[k, v[0], v[1]] for k, v in sorted(masked.items())[:examples]])


def registries_in(store):
    out = {}
    for c in sorted(os.listdir(store)):
        p = os.path.join(store, c, "registry.jsonl")
        if os.path.isfile(p):
            out[c] = p
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("store", help="gen2 store with <court>/registry.jsonl")
    ap.add_argument("--out", help="write the report JSON here")
    a = ap.parse_args(argv)
    rep = union(registries_in(a.store))
    s = json.dumps(rep, indent=1, sort_keys=True)
    if a.out:
        with open(a.out + ".tmp", "w") as f:
            f.write(s + "\n")
        os.replace(a.out + ".tmp", a.out)
    print(json.dumps({k: rep[k] for k in ("ok", "issuers", "keys_bound", "reused", "masked")}))
    return 0 if rep["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
