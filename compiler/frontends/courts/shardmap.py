"""Shard map of one generation (FLAG-70306): per court and shard the full build commit, the
implementation digest, key spec, core pin, parser, host and tree counts, read from each shard's
manifest.json. Written atomically to <gen>/SHARDS.json; prints one line per court with its pins."""
import json, os, sys, collections


def shard_map(gen):
    out = {}
    for court in sorted(os.listdir(gen)):
        cd = os.path.join(gen, court)
        if not os.path.isdir(cd):
            continue
        rows = []
        for s in sorted(os.listdir(cd)):
            mp = os.path.join(cd, s, "manifest.json")
            if not (s.startswith("s") and not s.endswith(".tmp") and os.path.exists(mp)):
                continue
            m = json.load(open(mp))
            t = m.get("trees") or {}
            rows.append(dict(shard=s, commit=m.get("commit"), implementation=m.get("implementation"),
                             key_spec=m.get("key_spec"), core_pin=m.get("core_pin"), parser=m.get("parser"),
                             host=m.get("host"), selection=(m.get("input") or {}).get("selection"),
                             emitted=t.get("emitted"), provisions=t.get("provisions"),
                             exit_code=m.get("exit_code")))
        pins = collections.Counter((r["commit"], r["implementation"]) for r in rows)
        out[court] = dict(shards=rows, pins=[dict(commit=c, implementation=i, shards=n)
                                            for (c, i), n in sorted(pins.items(), key=lambda x: -x[1])],
                          single_pin=len(pins) == 1)
    return out


if __name__ == "__main__":
    gen = sys.argv[1]
    m = shard_map(gen)
    tmp = os.path.join(gen, "SHARDS.json.tmp")
    json.dump(dict(generation=gen, courts=m), open(tmp, "w"), indent=1, sort_keys=True)
    os.replace(tmp, os.path.join(gen, "SHARDS.json"))
    for c, v in m.items():
        print(c, len(v["shards"]), " ".join("%s:%s×%d" % ((p["commit"] or "none")[:7], (p["implementation"] or "")[7:15], p["shards"])
                                           for p in v["pins"]))
