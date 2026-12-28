"""Rebuild manifest/locations.json: where every proof and every published error record sits in this repository.

Each proof file carries its stable id in its first lines: "-- proof-id: <id>" (Lean), "# proof-id: <id>" (Python),
"; proof-id: <id>" (SMT-LIB). Each Z3 question record in a .jsonl file carries "proof_id", and each error record
(a .json file with "record": "error") carries its "key". Ids never contain a path.
Detector code carries "# detector-id: <id>[,<id>...]" in its first lines; detectors whose code is elsewhere are
taken from pipeline/checks/REGISTRY.json (field source_repo). One detector may span several files. After moving or renaming files,
run from the repository root and commit the result:

    python3 tools/rebuild_manifest.py           # rewrite manifest/locations.json
    python3 tools/rebuild_manifest.py --check   # exit 1 when the committed manifest is out of date

Links: https://github.com/<owner>/<repo>/blob/<branch or commit>/<path>#L<line>. The blob is the git object id of the
file, so a link at an older commit can be checked against it."""
import hashlib, json, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
OUT = os.path.join('manifest', 'locations.json')
SKIP = {'.git', '.lake', '__pycache__', 'node_modules', 'manifest'}
HEAD = re.compile(r'^(?:--|#|;)\s*proof-id:\s*([A-Za-z0-9][A-Za-z0-9._-]*)\s*$')
DETHEAD = re.compile(r'^(?:#|--)\s*detector-id:\s*(\S+)')  # detectors: "# detector-id: <id>[,<id>] engine: <commit>" (19 Dec, detector registry)
REGISTRY = os.path.join('pipeline', 'checks', 'REGISTRY.json')
DECL = re.compile(r'^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable)\s+)*(?:theorem|lemma)\s+([^\s:({\[]+)', re.M)


ROLES = {}  # what each recorded solver question can show; these are not counted as proofs


def blob_id(b):
    return hashlib.sha1(b'blob %d\0' % len(b) + b).hexdigest()


def scan(root):
    proofs, errors, dups, detectors = {}, {}, [], {}

    def put(d, k, v):
        if k in d: dups.append(k)
        else: d[k] = v

    for here, dirs, files in os.walk(root):
        dirs[:] = sorted(x for x in dirs if x not in SKIP and not x.startswith('.'))
        for name in sorted(files):
            ext = os.path.splitext(name)[1]
            if ext not in ('.lean', '.py', '.smt2', '.jsonl', '.json'): continue
            full = os.path.join(here, name); rel = os.path.relpath(full, root).replace(os.sep, '/')
            with open(full, 'rb') as f: b = f.read()
            blob = blob_id(b)
            if ext in ('.lean', '.py', '.smt2'):
                first = b[:4000].decode('utf-8', 'replace').splitlines()[:3]
                if ext == '.py':  # detector code: one entry per detector id named in its header
                    for did in next((m.group(1).split(',') for m in map(DETHEAD.match, first) if m), []):
                        if did: detectors.setdefault(did, []).append([rel, blob])  # a detector may span several files (shared modules)
                pid = next((m.group(1) for m in map(HEAD.match, first) if m), None)
                if not pid: continue
                e = {'path': rel, 'blob': blob}
                if ext == '.lean':
                    t = b.decode('utf-8', 'replace'); decls = {}
                    for m in DECL.finditer(t):
                        ln = t.count('\n', 0, m.start()) + 1
                        decls.setdefault(m.group(1), ln); decls.setdefault(m.group(1).split('.')[-1], ln)
                    if decls: e['decls'] = decls
                put(proofs, pid, e)
            elif ext == '.jsonl':
                for i, line in enumerate(b.decode('utf-8', 'replace').split('\n'), 1):
                    if '"proof_id"' not in line: continue
                    try: row = json.loads(line)
                    except ValueError: continue
                    if pid := row.get('proof_id'): put(proofs, pid, {'path': rel, 'blob': blob, 'line': i}); ROLES[pid] = row.get('role', 'other')
            elif b'"record": "error"' in b[:200] or b'"record":"error"' in b[:200]:
                try: d = json.loads(b)
                except ValueError: continue
                if isinstance(d, dict) and d.get('record') == 'error' and d.get('key'): put(errors, d['key'], [rel, blob])
    reg = os.path.join(root, REGISTRY)  # detectors whose code is elsewhere in the repository, as recorded by the registry
    if os.path.exists(reg):
        with open(reg, 'rb') as f: d = json.loads(f.read())
        for did, e in sorted((d.get('detectors') or {}).items()):
            sp = e.get('source_repo')
            if did in detectors or not sp or not os.path.isfile(os.path.join(root, sp)): continue
            with open(os.path.join(root, sp), 'rb') as f: detectors[did] = [[sp, blob_id(f.read())]]
    return proofs, errors, dups, detectors


def counts(proofs, errors, detectors):
    q = [ROLES[k] for k in proofs if k in ROLES]
    return {'proof files': len(proofs) - len(q), 'solver questions': {r: q.count(r) for r in sorted(set(q))}, 'errors': len(errors), 'detectors': len(detectors)}


def render(proofs, errors, detectors):
    lines = ['{"format": 1,',
             ' "about": "Where each proof (by proof id), each error record (by key) and the code of each detector (by detector id) is. Rebuilt by tools/rebuild_manifest.py.",',
             f' "counts": {json.dumps(counts(proofs, errors, detectors))},', ' "proofs": {']
    lines += [f'  {json.dumps(k)}: {json.dumps(proofs[k], ensure_ascii=False, sort_keys=True)}' + (',' if i < len(proofs) - 1 else '') for i, k in enumerate(sorted(proofs))]
    lines += [' },', ' "errors": {']
    lines += [f'  {json.dumps(k)}: {json.dumps(errors[k], ensure_ascii=False)}' + (',' if i < len(errors) - 1 else '') for i, k in enumerate(sorted(errors))]
    lines += [' },', ' "detectors": {']
    lines += [f'  {json.dumps(k)}: {json.dumps(detectors[k], ensure_ascii=False)}' + (',' if i < len(detectors) - 1 else '') for i, k in enumerate(sorted(detectors))]
    lines += [' }', '}', '']
    return '\n'.join(lines).encode('utf-8')


def main(argv):
    root = ROOT
    for a in argv:
        if a.startswith('--root='): root = os.path.abspath(a[7:])
    proofs, errors, dups, detectors = scan(root)
    body = render(proofs, errors, detectors); out = os.path.join(root, OUT)
    if dups: print(f'warning: {len(dups)} ids appear more than once; the first path in sorted order is kept: ' + ', '.join(sorted(set(dups))[:10]), file=sys.stderr)
    if '--check' in argv:
        try:
            with open(out, 'rb') as f: same = f.read() == body
        except OSError: same = False
        print('manifest up to date' if same else 'manifest out of date: run python3 tools/rebuild_manifest.py')
        return 0 if same else 1
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out + '.tmp', 'wb') as f: f.write(body)
    os.replace(out + '.tmp', out)
    n = counts(proofs, errors, detectors); q = n['solver questions']; t = q.get('trivial control', 0)
    print(f"{OUT}: {n['proof files']} proof files, {sum(q.values()) - t} recorded solver questions and {t} trivial controls, {len(errors)} error records, {len(detectors)} detectors")
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
