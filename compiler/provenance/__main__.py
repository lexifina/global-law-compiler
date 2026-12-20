"""pf-resolver/1 command line (SPEC.md v1). Exit codes: 0 RESOLVED, 2 INVALID, 3 STALE, 4 AMBIGUOUS, 5 MISSING,
1 refused by an enforcing gate, 6 the key store cannot be opened.

  resolve KEY [--level L --unit U | --cc CC]   a p: key, a k: key or a legacy id (prov_id, level/unit|prov_id,
                                               cc|prov_id, r:/28-hex ledger key) -> one place or the candidates
  check FILE|-                                 glc-prov/1 records (one JSON or JSON lines) -> each resolved
  artefact FILE...                             the records of Lean / SMT / Python files (marks + sidecars)
  gate NAME (--record FILE | --artefact FILE [--decl D]) [--subject S]
                                               the mode of gate NAME decides (report: 0, logged), except that
                                               an artefact new since the cutoff must resolve (K17, gate.py)
  scan (--root DIR | --inventory status.jsonl) [--out F] [--summary F] [--no-store-ok]
                                               trace check; with --inventory, VERIFIED = compiles and resolves
  confirm [--level L --unit U] [--out F] [--summary F] [--min 0.99]
                                               resolve every registered record (registries.txt); run it before and
                                               after a re-index of a unit; exit 0 only above --min RESOLVED
  keys --text FILE (--bytes S E | --chars S E) the keys a producer writes for a span of a node text
"""
import argparse
import json
import os
import sys

from .model import AMBIGUOUS, INVALID, MISSING, RESOLVED, STALE, expression_key, quote_key, sha256_hex

CODES = {RESOLVED: 0, INVALID: 2, STALE: 3, AMBIGUOUS: 4, MISSING: 5, "METHOD_ONLY": 0}


def _src(args):
    from .store import StoreError, StoreSource
    try:
        return StoreSource(root=args.store) if args.store else StoreSource()
    except StoreError as e:
        print(json.dumps({"status": "NO_STORE", "reasons": [str(e)]}))
        sys.exit(6)


def _out(obj, pretty):
    print(json.dumps(obj, ensure_ascii=False, indent=1 if pretty else None, default=str))


def _records(path):
    data = sys.stdin.read() if path == "-" else open(path, encoding="utf-8").read()
    data = data.strip()
    if data.startswith("{") and "\n{" not in data:
        return [json.loads(data)]
    return [json.loads(l) for l in data.splitlines() if l.strip()]


def main(argv=None):
    ap = argparse.ArgumentParser(prog="python -m compiler.provenance", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--store", help="key-store root (default /data/lint/work/provenance-fix/store)")
    ap.add_argument("--pretty", action="store_true")
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("resolve")
    r.add_argument("key")
    r.add_argument("--level")
    r.add_argument("--unit")
    r.add_argument("--cc")
    c = sub.add_parser("check")
    c.add_argument("file")
    a = sub.add_parser("artefact")
    a.add_argument("files", nargs="+")
    a.add_argument("--allow-method", action="store_true")
    g = sub.add_parser("gate")
    g.add_argument("name")
    g.add_argument("--record")
    g.add_argument("--artefact")
    g.add_argument("--subject")
    g.add_argument("--decl", help="with --artefact: only this declaration (a ledger id file:decl)")
    g.add_argument("--allow-method", action="store_true", help="a file labelled `glc-prov: method` passes (no provision claim)")
    s = sub.add_parser("scan")
    s.add_argument("--root")
    s.add_argument("--inventory", help="the compile check's status.jsonl (scan exactly its artefacts)")
    s.add_argument("--glob", action="append", default=None)
    s.add_argument("--out", help="one JSON line per artefact")
    s.add_argument("--summary", help="write the summary JSON here too")
    s.add_argument("--no-store-ok", action="store_true", help="without a key-store release, still check record presence")
    cf = sub.add_parser("confirm")
    cf.add_argument("--level")
    cf.add_argument("--unit")
    cf.add_argument("--out")
    cf.add_argument("--summary")
    cf.add_argument("--min", type=float, default=0.99, help="exit 0 only if this share of records is RESOLVED")
    cf.add_argument("--shard", help="i/n: every n-th record from the i-th (parallel runs)")
    cf.add_argument("--registry", action="append", help="registry glob(s) instead of registries.txt")
    k = sub.add_parser("keys")
    k.add_argument("--text", required=True)
    k.add_argument("--bytes", nargs=2, type=int)
    k.add_argument("--chars", nargs=2, type=int)
    args = ap.parse_args(argv)

    if args.cmd == "keys":
        text = open(args.text, encoding="utf-8", newline="").read()
        tb = text.encode("utf-8")
        if args.chars:
            from .resolver import char_span
            s0, e0 = char_span(text, *args.chars)
        elif args.bytes:
            s0, e0 = args.bytes
        else:
            s0, e0 = 0, len(tb)
        q = tb[s0:e0]
        _out({"text_sha256": sha256_hex(tb), "expression_key": expression_key(text),
              "span": {"text_sha256": sha256_hex(tb), "start": s0, "end": e0}, "quote_sha256": sha256_hex(q),
              "quote_key": quote_key(q.decode("utf-8"))}, args.pretty)
        return 0

    from .gate import check_artefact, check_declaration, check_record, decide
    from .resolver import resolve_key
    if args.cmd == "resolve":
        res = resolve_key(args.key, _src(args), level=args.level, unit=args.unit, cc=args.cc)
        _out(res, args.pretty)
        return CODES.get(res["status"], 2)
    if args.cmd == "check":
        src, worst_code = _src(args), 0
        recs = _records(args.file)
        from .gate import prefetch_records
        prefetch_records(src, recs)
        for rec in recs:
            v = check_record(rec, src)
            _out({"artefact": (rec.get("artefact") or {}).get("id") if isinstance(rec, dict) else None,
                  "ok": v["ok"], "status": v["status"], "reasons": v["reasons"],
                  "places": [{k: p.get(k) for k in ("status", "node", "span", "quote", "url_class", "reasons")}
                             for p in (v["resolution"] or {}).get("places", [])]}, args.pretty)
            worst_code = max(worst_code, CODES.get(v["status"], 2))
        return worst_code
    if args.cmd == "artefact":
        src, worst_code = _src(args), 0
        for f in args.files:
            v = check_artefact(f, src, allow_method=args.allow_method)
            _out({"file": f, "ok": v["ok"], "status": v["status"], "reasons": v["reasons"][:12]}, args.pretty)
            worst_code = max(worst_code, 0 if v["ok"] else CODES.get(v["status"], 2) or 2)
        return worst_code
    if args.cmd == "gate":
        if bool(args.record) == bool(args.artefact):
            print("gate: give exactly one of --record or --artefact", file=sys.stderr)
            return 2
        from .scan import NoStore
        from .store import StoreError, StoreSource
        try:
            src = StoreSource(root=args.store) if args.store else StoreSource()
        except StoreError:
            src = NoStore()                  # nothing resolves without a release; report mode still logs the verdict
        from .gate import decide_parts, gate_artefact, record_identities
        subject = args.subject or args.record or args.artefact
        if args.record:             # K17: each record is one artefact; a new one (not in the legacy register) must resolve
            recs = _records(args.record)
            parts = [(record_identities(x), check_record(x, src)) for x in recs]
            passes, line = decide_parts(args.name, subject, parts or [([], dict(ok=False, status=INVALID, reasons=["no record"]))])
        else:                       # K17: a Lean file is decided per theorem (gate.gate_artefact)
            passes, line, _ = gate_artefact(args.name, subject, args.artefact, src, decl=args.decl, allow_method=args.allow_method)
        _out(line, args.pretty)
        return 0 if passes else 1
    if args.cmd == "confirm":
        from .scan import confirm
        shard = tuple(int(x) for x in args.shard.split("/")) if args.shard else None
        summary = confirm(_src(args), registries=args.registry, level=args.level, unit=args.unit, out=args.out, shard=shard)
        import datetime
        summary["t"] = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        if args.summary:
            with open(args.summary + ".tmp", "w", encoding="utf-8") as f:
                json.dump(summary, f, indent=1)
            os.replace(args.summary + ".tmp", args.summary)
        _out(summary, args.pretty)
        return 0 if summary["records"] and summary["share_resolved"] >= args.min else 1
    if args.cmd == "scan":
        from .scan import NoStore, scan
        from .store import StoreError, StoreSource
        if not (args.root or args.inventory):
            print("scan: give --root or --inventory", file=sys.stderr)
            return 2
        try:
            src = StoreSource(root=args.store) if args.store else StoreSource()
        except StoreError as e:
            if not args.no_store_ok:
                print(json.dumps({"status": "NO_STORE", "reasons": [str(e)]}))
                return 6
            src = NoStore()
        summary = scan(args.root, src, patterns=args.glob, out=args.out, inventory=args.inventory)
        if args.summary:
            import datetime
            summary["t"] = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
            with open(args.summary + ".tmp", "w", encoding="utf-8") as f:
                json.dump(summary, f, indent=1)
            os.replace(args.summary + ".tmp", args.summary)
        _out(summary, args.pretty)
        return 0 if summary["failed"] == 0 else 1
    return 2


if __name__ == "__main__":
    sys.exit(main())
