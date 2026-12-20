"""Acceptance verdict for one branch (independent verifier; a self-test is never a pass).

python -m glcv.accept --branch B --commit C --base M --scope fixture|live --stage prototype|operational
       --step 0|1|P1..P9 (--bundle DIR | --fixture) [--bundle2 DIR] [--rebuild DIR] [--corpus DIR ...]
       [--verdicts FILE] [--self-test] --out FILE

Status values per threshold: pass, fail, pending (evidence due, e.g. blind readers not yet run),
unavailable (no evidence landed), blocked (cannot be measured: named blocker). Overall is pass only
when every applicable threshold is pass; fixture scope is never a live pass."""
import argparse, json, math, sys, time
from . import checks, court, planted, retention as ret, sample, spec
from .bundle import Bundle

VERIFIER = "glc-verify"
MIN_KINDS = 50
COVER = {"structured": 0.99, "print_marked": 0.95}
PILOTS = {  # Decisions tab thresholds, measured only from a pilot's own landed evidence
    "P1": "count 99.5 %, text 100 %", "P2": "labels 99.5 % (or 95 % with paths off); full history fails closed without real dated contents",
    "P3": "95 / 90", "P4": "27/30", "P5": "95 %", "P6": "each court 95 % on 30",
    "P7": "node count equal to frozen per-file inventory, spans 100 %", "P8": "hash rebuild, page per node, 27/30",
    "P9": "98 % of 200 per language; twins 95 %; suffix < 0.1 %"}

def _num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)

def th(name, status, value=None, den=None, threshold=None, evidence=None, **kw):
    """One threshold row. value and den are always numbers: a row with nothing measured carries
    0 of 0 and computed false, and such a row never has status pass."""
    computed = _num(value) and _num(den) and den > 0
    if not computed:
        value, den = (value if _num(value) else 0), (den if _num(den) else 0)
        if status == "pass":
            status = "fail"
    d = dict(threshold=name, status=status, value=value, den=den, rule=threshold or "",
             evidence=evidence or "", computed=computed)
    d.update(kw)
    return d

class Corpus(dict):
    def __init__(self):
        super().__init__()
        self.works = set()
        self.withdrawn = set()
        self.decisions = {}
        self.conflicts = set()


def corpus_map(bundles):
    """node_key -> (tree_id, ord path) over the other landed bundles (identifier uniqueness across
    the corpus), plus .works (held works) and .decisions: decision_id -> (row, work, ids proved by
    K05 in the row's own bundle). A decision_id held with different rows is dropped (conflict); an
    official id or alias that K05 does not prove in its own bundle is never used to match."""
    m = Corpus()
    claims, conflicts, linked = {}, set(), []
    for ob in bundles or []:
        oi = checks.Index(ob)
        m.works.update(checks.held_works(oi))
        # Compare the same source across shards before trusting any positive evidence.
        for source in ob.rows("source"):
            h = checks.bare(source.get("source_sha256"))
            w = source.get("withdrawn")
            if claims.setdefault(h, w) != w:
                conflicts.add(h)
        if (checks.c01_replacement(oi)["ok"] and checks.c01_source_hash(oi)["ok"]
                and checks.c01_text_hash(oi)["ok"]):
            for r in ob.rows("rendition"):
                text = r.get("text")
                for h in (text, oi.texts.get(text, {}).get("source_sha256")):
                    if oi.sources.get(h, {}).get("withdrawn") and r.get("work"):
                        linked.append((checks.bare(h), r["work"]))
        # an id or alias that K05 does not prove in its own bundle is never trusted elsewhere
        unproved_ids = court.k05_failures(oi)[0]
        for row in ob.rows("decision"):
            k = row.get("decision_id")
            if not isinstance(k, str) or not k:
                continue
            bad_ids = {x[2] for x in unproved_ids if x[0] == k and len(x) > 2}
            whole = k in {x[0] for x in unproved_ids if len(x) <= 2}
            proved = tuple(sorted(x[1] for x in (row.get("official_ids") or []) + (row.get("aliases") or [])
                                  if isinstance(x, (list, tuple)) and len(x) == 2 and isinstance(x[1], str)
                                  and x[1].strip() and x[1] not in bad_ids and not whole))
            record = (row, oi.work_of(oi.trees.get(row.get("tree_id")) or {}), proved)
            if m.decisions.setdefault(k, record) != record:
                m.conflicts.add(k)
        for n in oi.nodes:
            m[n.get("node_key")] = (n.get("tree_id"), tuple(oi.ord_path(n) or ()))
    m.withdrawn.update(work for h, work in linked if h not in conflicts)
    for key in m.conflicts:
        m.decisions.pop(key, None)
    return m

def population(check, b):
    """What a check with an empty denominator should have examined, counted from the tables and
    never from the check itself: (count, what). None: the check has no such exemption."""
    rows = b.rows
    dec = len(rows("decision")) + sum(1 for n in rows("node") if n.get("kind") in spec.DECISION_KINDS)
    if check == "C01_replay_source":
        return sum(1 for t in rows("text") if t.get("method") == "as_received"), "texts with method as_received"
    if check == "C02_roles":
        parents = {n.get("parent_key") for n in rows("node")}
        return (sum(1 for n in rows("node") if n.get("kind") in spec.CONTAINER_WORDS
                    and n.get("node_key") in parents), "word-bearing nodes with children")
    if check == "K06_decision_citations":
        return (dec + sum(1 for r in rows("reference") if r.get("cited_as")),
                "decision rows, decision-kind nodes and references with cited_as")
    if check == "K07_dockets":
        return len(rows("docket")) + len(rows("decision")), "docket rows and decision rows"
    if check[:1] == "K":
        return dec, "decision rows and decision-kind nodes"
    return None

def hard(b, corpus, step="0"):
    """Every structural check must examine something. A check whose denominator is 0 fails the row
    as uncomputed, unless the bundle holds none of what it examines (a count shown in the row) and,
    for the court checks, the step is not the court pilot."""
    res, ix = checks.run_all(b, corpus)
    fails = [r for r in res if not r["ok"]]
    na, uncomputed = {}, []
    for r in res:
        if r["den"] != 0 or not r["ok"]:
            continue
        pop = population(r["check"], b)
        if pop is not None and pop[0] == 0 and not (step == "P6" and r["check"][:1] == "K"):
            na[r["check"]] = "0 " + pop[1]
        else:
            uncomputed.append(r["check"])
    good = len(res) - len(fails) - len(na) - len(uncomputed)
    out = th("hard_checks_zero_failures", "pass" if not fails and not uncomputed else "fail", good,
             len(res) - len(na), "every structural check examines something and has 0 failures",
             "checks.run_all on bundle",
             failed=[dict(check=r["check"], num=r["num"], den=r["den"], examples=r["examples"][:2]) for r in fails],
             uncomputed=uncomputed, not_applicable=na,
             per_check={r["check"]: [r["num"], r["den"]] for r in res})
    return out, ix

def cover(ix, applicable):
    c = checks.coverage(ix)
    rows = []
    for k, (num, den) in c.items():
        if not applicable:
            rows.append(th("coverage_" + k, "not_applicable", num, den, ">= %.0f %%" % (100 * COVER[k]),
                           "step does not parse"))
        elif den == 0:
            rows.append(th("coverage_" + k, "not_applicable", 0, 0, ">= %.0f %%" % (100 * COVER[k]), "no such bytes"))
        else:
            rows.append(th("coverage_" + k, "pass" if num / den >= COVER[k] else "fail", round(num / den, 5), den,
                           ">= %.0f %%" % (100 * COVER[k]), "non-blank bytes owned by nodes"))
    return rows

def planted_row(b, corpus, scope="fixture"):
    """The planted mutations name fixture rows (ref-1, ref-d1, ...), so the suite always runs on the
    fixture bundle: it measures the harness's power to reject each fault kind. On a live scope the
    live bundle's own checks are the hard row, never replaced by this one."""
    on = "fixture"
    if scope == "live":
        from fixtures.synth import build
        b, corpus, on = build(), None, "fixture (live bundle checked by hard_checks)"
    clean_ok, rows = planted.run_suite(b, corpus)
    applied = [r for r in rows if not r["error"]]
    rejected = [r for r in applied if r["rejected"]]
    kinds = len(rows)
    if not clean_ok or len(rejected) < len(applied) or kinds < MIN_KINDS:
        st = "fail"
    elif len(applied) < len(rows):
        st = "blocked"   # some mutations do not fit this bundle's content: not measured, never a pass
    else:
        st = "pass"
    return th("planted_faults_all_rejected", st, len(rejected), kinds,
              "every planted fault rejected by its named check; >= %d kinds; clean bundle passes" % MIN_KINDS,
              "planted.run_suite on the bundle", clean_ok=clean_ok, measured_on=on,
              checks_covered=len({r["check"] for r in rows}),
              not_rejected=[r["fault"] for r in rows if not r["rejected"]][:20],
              inapplicable=[r["fault"] for r in rows if r["error"]][:20])

def determinism(b, b2):
    if b2 is None:
        return th("determinism_two_clean_runs", "unavailable", None, None, "two clean runs identical",
                  "second run not supplied")
    r = checks.c04_determinism(b, b2)
    return th("determinism_two_clean_runs", "pass" if r["ok"] else "fail", r["num"], r["den"],
              "two clean runs identical (run-local fields excluded)", "c04_determinism", examples=r["examples"],
              digest_a=b.digest(), digest_b=b2.digest(), identical_digest=b.digest() == b2.digest())

def retention_row(b, rb):
    if rb is None:
        return th("parser_change_key_retention", "unavailable", None, None,
                  "identical text keeps provision key and expression key across a parser change",
                  "parser-change rebuild not supplied")
    def snapshot(bundle):
        sources = [s.get("source_sha256") for s in bundle.rows("source")]
        parsers = {}
        for tree in bundle.rows("tree"):
            rid = tree.get("rendition")
            parser = ((tree.get("build_spec") or {}).get("digests") or {}).get("parser")
            if not rid or rid in parsers or not isinstance(parser, str) or not parser.strip():
                return None
            parsers[rid] = parser
        if not parsers or not sources or not all(isinstance(h, str) and h for h in sources):
            return None
        return sorted(sources), parsers
    old, new = snapshot(b), snapshot(rb)
    if (not old or not new or old[0] != new[0] or old[1].keys() != new[1].keys()
            or any(new[1][k] == v for k, v in old[1].items())):
        return th("parser_change_key_retention", "fail", 0, 1,
                  "changed parser on every rendition of the same source population")
    r = ret.retention(b, rb)
    return th("parser_change_key_retention", "pass" if r["ok"] else "fail", r["num"], r["den"],
              "identical text keeps provision key and expression key across a parser change",
              "retention.retention old vs rebuild", examples=r["examples"],
              provision_keys_compared=r["provision_keys_compared"],
              occurrence_keys_changed=r["occurrence_keys_changed"])

def blind_rows(ix, verdicts_path):
    """Blind samples: per check, node kind and language family, n >= 30, >= 95 %. Without reader
    verdicts this is pending, never pass."""
    if not verdicts_path:
        return [th("blind_samples", "pending", None, None, ">= 95 % on fresh n >= 30 per check, kind, family; "
                   "a wrong from either reader blocks", "reader verdicts not yet supplied")]
    def unique(pairs):
        obj = dict(pairs)
        if len(obj) != len(pairs):
            raise ValueError("duplicate verdict field")
        return obj

    def malformed():
        return [th("blind_samples", "fail", None, None, "well-formed blind verdicts",
                   "malformed or duplicate verdict data")]

    try:
        with open(verdicts_path, encoding="utf-8") as stream:
            data = json.load(stream, object_pairs_hook=unique)
    except ValueError:
        return malformed()
    if not isinstance(data, dict) or not data:
        return blind_rows(ix, None)
    rows = []
    for stratum, d in sorted(data.items()):   # {stratum: {"ids": [...], "verdicts": {id: [v1, v2]}}}
        if not stratum.strip() or not isinstance(d, dict) or "ids" not in d:
            return malformed()
        s = sample.score(d["ids"], d.get("verdicts"))
        # A reader file cannot establish its own population or freshness.
        # Until the independent reservation is bound, retain negative evidence only.
        if s["state"] == "pass":
            s = dict(s, state="pending")
        rows.append(th("blind:" + stratum, s["state"], s.get("right"), s.get("n"), ">= ceil(0.95 n), n >= 30",
                       "no independent reservation bound; reader verdicts " + str(verdicts_path)))
    return rows

def pilot_rows(step):
    if step in PILOTS:
        return [th(step + "_threshold", "unavailable", None, None, PILOTS[step], "no pilot evidence landed")]
    return []

def overall(rows, scope, self_test):
    st = [r["status"] for r in rows if r["status"] != "not_applicable"]
    if "fail" in st:
        res = "fail"
    elif any(s in ("pending", "unavailable", "blocked") for s in st):
        res = "incomplete"
    else:
        res = "pass"
    if self_test and res == "pass":
        res = "self-test-only"
    if scope == "fixture" and res == "pass":
        res = "fixture-pass"   # never a live pass
    return res

def merge_checks(rows):
    """The merge-gate view: each threshold with its value and pass. Only status pass counts as pass;
    pending, unavailable, blocked and fail are all false. not_applicable is listed and not counted."""
    out = {}
    for r in rows:
        k = r["threshold"]
        i = 2
        while k in out:
            k = "%s#%d" % (r["threshold"], i); i += 1
        out[k] = {"value": r.get("value", 0), "denominator": r.get("den", 0), "pass": r["status"] == "pass",
                  "status": r["status"], "threshold": r.get("rule") or "",
                  "computed": bool(r.get("computed"))}
    return out

def verdict(b, *, branch, commit, base, scope, stage, step, b2=None, rebuild=None, corpus=None,
            verdicts=None, self_test=False, parses=True):
    rows = []
    h, ix = hard(b, corpus, step)
    rows.append(h)
    rows += cover(ix, parses)
    rows.append(planted_row(b, corpus, scope))
    rows.append(determinism(b, b2))
    rows.append(retention_row(b, rebuild))
    rows += blind_rows(ix, verdicts)
    rows += pilot_rows(step)
    res = overall(rows, scope, self_test)
    checks = merge_checks(rows)
    every = bool(checks) and all(c["pass"] for c in checks.values() if c["status"] != "not_applicable")
    return {
        "branch": branch, "commit": commit, "pass": bool(every and not self_test and not (scope == "fixture" and step in PILOTS)), "checks": checks,
        "verifier": VERIFIER, "kind": "self-test" if self_test else "independent verdict",
        "branch": branch, "tested_commit": commit, "base": base, "scope": scope, "stage": stage,
        "step": step, "bundle": b.path or "in-memory bundle", "bundle_digest": b.digest(), "manifest": b.manifest,
        "denominators": {t: len(r) for t, r in sorted(b.tables.items())},
        "thresholds": rows, "overall": res,
        "rule": "overall pass only when every applicable threshold passes; pending, unavailable or blocked "
                "give incomplete; fixture scope is never a live pass; a self-test is never a pass",
        "at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}

def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--bundle"); ap.add_argument("--fixture", action="store_true")
    ap.add_argument("--bundle2"); ap.add_argument("--rebuild"); ap.add_argument("--corpus", action="append")
    ap.add_argument("--branch", required=True); ap.add_argument("--commit", required=True)
    ap.add_argument("--base", required=True)
    ap.add_argument("--scope", choices=["fixture", "live"], required=True)
    ap.add_argument("--stage", choices=["prototype", "operational"], required=True)
    ap.add_argument("--step", default="0"); ap.add_argument("--verdicts")
    ap.add_argument("--self-test", action="store_true"); ap.add_argument("--no-parse", action="store_true")
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    if a.fixture:
        from fixtures.synth import build
        b, b2, rb = build("fixture-parser-1"), build("fixture-parser-1"), build("fixture-parser-2")
        b.path = "fixtures.synth:build(fixture-parser-1)"
    else:
        b = Bundle.load(a.bundle)
        b2 = Bundle.load(a.bundle2) if a.bundle2 else None
        rb = Bundle.load(a.rebuild) if a.rebuild else None
    corpus = corpus_map([Bundle.load(p) for p in a.corpus or []])
    v = verdict(b, branch=a.branch, commit=a.commit, base=a.base, scope=a.scope, stage=a.stage, step=a.step,
                b2=b2, rebuild=rb, corpus=corpus, verdicts=a.verdicts, self_test=a.self_test,
                parses=not a.no_parse)
    tmp = a.out + ".tmp"
    with open(tmp, "w") as f:
        json.dump(v, f, indent=1, sort_keys=False, default=str)
    import os; os.replace(tmp, a.out)
    print(a.branch, v["overall"], " ".join("%s=%s" % (r["threshold"], r["status"]) for r in v["thresholds"]))
    return 0 if v["overall"] in ("pass", "fixture-pass") else 1

if __name__ == "__main__":
    sys.exit(main())
