#!/usr/bin/env python3
"""Write docs/SCHEMA.md from the schema files: the core record types (schema/core/*.txt), the versioned row
schemas of the identity contract (compiler/schema/identity/v1/*.json), the provenance keys and the glc-prov/1
record (value lists read from compiler/provenance and compiler/ids, rules summarised from the provenance SPEC)
and the profiles (schema/profiles).

    python3 -I tools/schema_doc.py > docs/SCHEMA.md      # regenerate
    python3 -I tools/schema_doc.py --check               # exit 1 if docs/SCHEMA.md is out of date

Standard library only; Python files are parsed, never imported. The schema files are not changed: their
digest is a build input of some front ends.
"""
import ast
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CORE = ROOT / 'schema' / 'core'
IDENTITY = ROOT / 'compiler' / 'schema' / 'identity' / 'v1'
PROFILES = ROOT / 'schema' / 'profiles'
PROV = ROOT / 'compiler' / 'provenance'
IDS = ROOT / 'compiler' / 'ids'
OUT = ROOT / 'docs' / 'SCHEMA.md'
# The provenance SPEC is held with the key-store builders, not in this repository: name the version summarised.
# Change it only together with the rules text in provenance_section (a new SPEC version is announced in its plan).
PROV_SPEC = 'SPEC.md v1.5 (17 Dec 2026) of work/provenance-fix on the lint server'
NEED = {'R': 'required', 'O': 'optional', 'C': 'conditional'}
HEAD = re.compile(r'^## (\d+)\. (.+?)(?: \(`([a-z_]+)`\))?(?:: (.*))?$')
# Field types that name another record type: (pattern, table numbers).
TYPE_LINKS = [
    (r'\bnode( key)?\b', [3]), (r'\binstrument\b', [4]), (r'\bdecision\b', [5]), (r'\bexpression id\b', [17]),
    (r'\breference row\b', [7]), (r'\beffect row\b', [9]), (r'\bdocket row\b', [21]), (r'\brun id\b', [12]),
    (r'\brendition id\b', [29]), (r'\bacquisition id\b', [31]), (r'\bdocument id\b', [4, 5]),
    (r'^span\b|\btext hash\b', [2]),
]
# Field names that hold the key of another record type.
NAME_LINKS = {'source_sha256': 1, 'text_sha256': 2, 'text': 2, 'node_key': 3, 'parent_key': 3, 'root_key': 3,
              'instrument': 4, 'instrument_id': 4, 'decision': 5, 'decision_id': 5, 'expression': 17,
              'expression_id': 17, 'rendition': 29, 'rendition_id': 29, 'tree': 30, 'tree_id': 30, 'acquisition': 31,
              'acquisition_id': 31}


def tables():
    out, cur = [], None
    for f in sorted(CORE.glob('*.txt')):
        for line in f.read_text(encoding='utf-8').splitlines():
            m = HEAD.match(line)
            if m:
                cur = dict(no=int(m[1]), title=m[2], name=m[3], what=m[4] or '', file=f.name, note='', fields=[])
                out.append(cur)
            elif cur and line.startswith('> '):
                cur['note'] += line[2:]
            elif cur and line.count('|') == 4:
                name, typ, need, desc, example = line.split('|')
                cur['fields'].append(dict(name=name, type=typ, need=need, desc=desc, example=example))
    return out


def first_sentence(s, least=40):
    """The first sentence of s (several while shorter than `least` characters)."""
    out = ''
    for m in re.finditer(r'.+?[.;](?:\s+(?=[A-Z`"(])|$)', s):
        out = s[:m.end()].rstrip()
        if len(out) >= least:
            break
    return out or s


def links(field, names):
    found = [NAME_LINKS[field['name']]] if field['name'] in NAME_LINKS else []
    for pat, nos in TYPE_LINKS:
        if re.search(pat, field['type']):
            found += nos
    found += [int(n) for n in re.findall(r'\btables? (\d+)\b', field['desc'])]
    found += [int(n) for a in re.findall(r'\btables? (\d+(?:(?:, | and | or )\d+)+)', field['desc'])
              for n in re.findall(r'\d+', a)]
    return [n for n in dict.fromkeys(found) if n in names]


def label(t):
    return f'`{t["name"]}`' if t['name'] else t['title']


def anchor(t):
    return f'#{t["no"]}-' + re.sub(r'[^a-z0-9 -]', '', t['title'].lower()).replace(' ', '-')


def esc(s):
    return s.replace('|', '\\|').replace('\n', ' ')


def is_key(f):
    return bool(re.match(r'(Row key|Key)\b', f['desc']))


def core_section(ts):
    names = {t['no']: t for t in ts}
    w = ['## Core record types (`schema/core`)', '',
         f'{len(ts)} record types, {sum(len(t["fields"]) for t in ts)} fields. Required: R in the files; conditional (C): '
         'required when the condition in its description holds; optional (O). "Links to" lists the record types a field '
         'points at, from its type and the tables its description names.', '',
         '| No. | Record type | One row per | Key fields | Links to |', '|---:|---|---|---|---|']
    for t in ts:
        keys = ', '.join(f'`{f["name"]}`' for f in t['fields'] if is_key(f)) or '-'
        to = sorted({n for f in t['fields'] for n in links(f, names) if n != t['no']})
        what = re.sub(r'^one row per ', '', t['what'])
        w.append(f'| {t["no"]} | [{esc(label(t))}]({anchor(t)}) | {esc(what) or "-"} | {keys} | '
                 + (', '.join(f'[{n}]({anchor(names[n])})' for n in to) or '-') + ' |')
    for t in ts:
        w += ['', f'### {t["no"]}. {t["title"]}', '',
              (f'Table `{t["name"]}`' if t['name'] else 'No table of its own') + f', [{t["file"]}](../schema/core/{t["file"]})'
              + (f': {esc(t["what"])}.' if t['what'] else '.'), '']
        if t['note']:
            w += ['> ' + esc(first_sentence(t['note'], 160)), '']
        w += ['| Field | Type | Need | Links to | Meaning (first sentence) |', '|---|---|---|---|---|']
        for f in t['fields']:
            to = ', '.join(f'[{n}]({anchor(names[n])})' for n in links(f, names) if n != t['no']) or '-'
            key = ' **key**' if is_key(f) else ''
            w.append(f'| `{esc(f["name"])}`{key} | {esc(f["type"])} | {NEED.get(f["need"], f["need"])} | {to} | '
                     f'{esc(first_sentence(f["desc"]))} |')
    return w


def kind_of(p):
    if '$ref' in p:
        return p['$ref'].split('/')[-1]
    if p.get('oneOf') or p.get('anyOf'):
        return ' or '.join(dict.fromkeys(kind_of(a) for a in p.get('oneOf') or p.get('anyOf')))
    if 'enum' in p:
        return 'one of ' + ', '.join(f'`{v}`' for v in p['enum'][:6]) + (' ...' if len(p['enum']) > 6 else '')
    if 'const' in p:
        return f'`{p["const"]}`'
    t = p.get('type', 'any')
    t = ' or '.join(t) if isinstance(t, list) else t
    if t == 'array' and isinstance(p.get('items'), dict):
        t += ' of ' + kind_of(p['items'])
    return t


def identity_section():
    w = ['## Identity rows (`compiler/schema/identity/v1`)', '',
         'Versioned JSON Schema files (draft 2020-12) of the contract `identity/1` ([compiler/IDENTITY.md]'
         '(../compiler/IDENTITY.md), [README](../compiler/schema/identity/v1/README.md)). A schema checks the written form '
         'of a row only; registration, hashing to its own key and the other cross-row rules are checked by `compiler/ids`.', '']
    for f in sorted(IDENTITY.glob('*.schema.json')):
        d = json.loads(f.read_text(encoding='utf-8'))
        props, req = d.get('properties') or {}, d.get('required') or []
        w += [f'### {d.get("title") or f.name}', '', f'[{f.name}](../compiler/schema/identity/v1/{f.name})'
              + (f': {esc(first_sentence(d["description"]))}' if d.get('description') else '') + '']
        if props:
            w += ['', '| Field | Type | Need |', '|---|---|---|']
            for k, p in props.items():
                w.append(f'| `{k}` | {esc(kind_of(p))} | {"required" if k in req else "optional"} |')
        elif d.get('oneOf') or d.get('anyOf'):
            alts = [d.get('$defs', {}).get(a['$ref'].split('/')[-1], a) if '$ref' in a else a
                    for a in d.get('oneOf') or d.get('anyOf')]
            for a in alts:
                ap, ar = a.get('properties') or {}, a.get('required') or []
                form = a.get('title') or next((v['const'] for v in ap.values() if 'const' in v), kind_of(a))
                w += ['', f'Form `{form}`:', '', '| Field | Type | Need |', '|---|---|---|']
                w += [f'| `{k}` | {esc(kind_of(p))} | {"required" if k in ar else "optional"} |' for k, p in ap.items()]
        elif d.get('$defs'):
            w += ['', 'Shared written forms (identifiers and values), referred to by name in the tables above and below:',
                  '', '| Form | Written form | Note |', '|---|---|---|']
            for k, p in d['$defs'].items():
                form = f'`{p["pattern"]}`' if 'pattern' in p else esc(kind_of(p))
                if p.get('type') == 'object':
                    req = p.get('required') or []
                    form = 'object: ' + ', '.join(f'`{n}`' + ('' if n in req else ' (optional)')
                                                  for n in p.get('properties') or {})
                w.append(f'| `{k}` | {form} | {esc(first_sentence(p.get("description", ""))) or "-"} |')
        w.append('')
    return w


def constants(path):
    """Module-level constants of a Python file that are literals (or tuples of such names), without importing it."""
    out = {}
    for node in ast.parse(path.read_text(encoding='utf-8')).body:
        if not (isinstance(node, ast.Assign) and len(node.targets) == 1):
            continue
        tgt, val = node.targets[0], node.value
        pairs = (zip(tgt.elts, val.elts) if isinstance(tgt, ast.Tuple) and isinstance(val, ast.Tuple)
                 and len(tgt.elts) == len(val.elts) else [(tgt, val)])
        for t, v in pairs:
            if not isinstance(t, ast.Name):
                continue
            try:
                out[t.id] = ast.literal_eval(v)
            except (ValueError, TypeError, SyntaxError):
                if isinstance(v, ast.Tuple) and all(isinstance(e, ast.Name) and e.id in out for e in v.elts):
                    out[t.id] = tuple(out[e.id] for e in v.elts)
    return out


def docstring(path):
    return ast.get_docstring(ast.parse(path.read_text(encoding='utf-8'))) or ''


def one_of(values):
    return 'one of ' + ', '.join(f'`{v}`' for v in values)


def provenance_section():
    m, pk, cn = constants(PROV / 'model.py'), constants(PROV / 'provkeys.py'), constants(IDS / 'canon.py')
    st = constants(PROV / 'store.py')
    hexkey = lambda p: f'`{p}:` + 64 lower-case hex'
    minted = (f'`{cn["MINTED"]["provision"]}:` + serial in base 32 (at least 7 of `{cn["B32"]}`) + 2 hex check '
              '(`compiler/ids/registry.key_token("provision", serial)`; form `provision_key` above)')
    place_form = {
        'provision_key': (minted, 'the provision (minted, see below)'),
        'address': ('`leg:<J>/<act_ident>#<label_path>`', 'where the provision stands'),
        'expression_key': (hexkey('e') + ': `compiler/ids/keys.pexpr_key(text)`', 'the words of the version cited'),
        'text_sha256': ('64 lower-case hex', 'SHA-256 of the node text (UTF-8), the index column'),
        'snapshot': (hexkey('s'), 'the index state read: must be the snapshot of the tree actually read'),
        'level': (one_of(m['LEVELS']) + ' (code)', 'which holding'),
        'unit': ('text', 'the unit within the level'),
        'span': ('`{text_sha256, start, end}`, UTF-8 bytes, 0-based, end exclusive',
                 '`span.text_sha256` equals the place\'s `text_sha256`'),
        'quote_sha256': ('64 lower-case hex', 'SHA-256 of the exact bytes `text[start:end]`'),
        'quote_key': (hexkey('k'), 'the quoted words, normalised'),
    }
    optional = [
        ('role', one_of(m['ROLES']) + ' (code)', 'optional', 'a counted error has exactly one `witness` place'),
        ('span_basis', one_of(('recorded', 'reader_position')), 'conditional',
         'required when the quoted bytes occur more than once in the node; a span found by searching for the first '
         'occurrence is never a resolution (the resolver answers ambiguous with every candidate)'),
        ('quote', 'text', 'optional', 'display copy of the quoted words (cut at 200 characters by the producer); '
         'the hashes cover the whole span'),
        ('official_url', 'text', 'optional', 'the publisher\'s page for the provision or act'),
        ('official_scope', one_of(pk['_SCOPES']) + ' (code)', 'optional', 'what the official URL shows'),
        ('legacy', '`{prov_id, ledger_key}`', 'optional', 'informational: never used to resolve'),
    ]
    w = ['## Provenance keys and the `glc-prov/1` record (marked section: summary of the provenance SPEC)', '',
         f'> **Source.** This section summarises sections 0, 2-4 and 6-8 of the provenance keys specification, '
         f'{PROV_SPEC}. That file is binding and is not part of this repository; where this summary and the '
         'specification differ, the specification holds. Value lists marked "(code)" are read from '
         '`compiler/provenance` and `compiler/ids` when this page is generated. Code: '
         '[compiler/provenance/provkeys.py](../compiler/provenance/provkeys.py) (derivation), '
         '[model.py](../compiler/provenance/model.py) (record and written-form checks), '
         '[gate.py](../compiler/provenance/gate.py) (in-file marks and gates); design: '
         '[compiler/IDENTITY.md](../compiler/IDENTITY.md) section A7.', '',
         '> **Status.** No schema file describes these keys or the `glc-prov/1` record: their written form is checked '
         'in code (`model.form_errors`, `model.record_errors`) and by the gate, not by a schema.', '',
         '### Keys a downstream record cites', '',
         '| Field | Written form | Names | Stable under |', '|---|---|---|---|',
         f'| `provision_key` | {minted} | the provision, across holdings, folder layouts and versions | folder moves, '
         're-index, re-clone, history rewrite, amendment (address kept), renumbering (through the alias table) |',
         '| `address` | `leg:<J>/<act_ident>#<label_path>` | where the provision stands, for people and for matching | '
         'folder moves (no folder path in it) |',
         f'| `expression_key` | {hexkey("e")} | the exact words of one version (normalised) | everything except a change '
         'of words |',
         '| `text_sha256` | 64 lower-case hex | the node text bytes as indexed | as `expression_key`, but byte-exact |',
         f'| `quote_key` | {hexkey("k")} | the quoted words (normalised: re-found after reflow) | as `expression_key` |',
         '| `quote_sha256` + `span` | 64 lower-case hex + `{text_sha256, start, end}` | the exact quoted bytes | as '
         '`text_sha256` |',
         f'| `snapshot` | {hexkey("s")} | the index state (texts and numbering of one unit) a proof was run over | '
         'folder moves; changes with any text or label change |',
         f'| `store` | {hexkey("g")} (form `manifest_key` above) | the key-store release the keys were taken from | '
         'content-addressed |', '',
         'Never cited as identity: `prov_id` (`act_id#path`, where `act_id` is a folder path), `~N` suffixes, ledger '
         'keys (`r:...`, 28 hex), file paths, theorem names. They survive only as aliases (alias schemes `lint-prov`, '
         '`lint-prov-bare`, `lint-file`, `ledger-key`, `layout-new`, `act`; one-to-many is `ambiguous`, never resolved '
         'by guessing).', '',
         '### Provision key `p:` and address', '',
         '- Minted, never derived from position: one mint per distinct address in an append-only registry '
         '(generation `pf-1` first), serials from 1, written form `key_token("provision", serial)`. A `p:` is always '
         'read together with the store release `g:` the record carries.',
         '- Generation 1 mints in the UTF-8 byte order of `address`, so the same content gives the same keys; folder '
         'paths never enter. A later generation matches each occurrence by address, then by expression key and label '
         'path inside the re-found act: a match keeps the key, no match mints, several candidates are `ambiguous` and '
         'never re-keyed silently.',
         '- One provision held in several holdings is one address and one key (each holding is an occurrence row); '
         'different texts under one key are versions of it (flag `versions_differ`).',
         '- `J`: the jurisdiction from the unit\'s `META.json` (national: `cc`; nat2: `parent_cc`; sub, local, intl: '
         'the unit\'s own `cc`), lower-case ASCII.',
         f'- `act_ident`: the first basis that applies, in order {", ".join(f"`{b}`" for b in pk["ACT_BASES"])} (code): '
         'an ELI path, a CELEX number, a document-level official URL (each only when unique in the unit), a head hash '
         f'of the normalised title (at least {pk["MIN_TITLE"]} characters, unique in the unit), else a hash of the '
         'sorted text hashes of the act\'s provisions. Fixed once given: a re-found act keeps it.',
         '- `label_path`: the index `path` list joined by `/` (for example `art:3/par:2`). A label path repeated in '
         'one act takes `~b` + the first 12 hex of `text_sha256` on every occurrence; byte-identical duplicates add '
         '`~<k>` by order among identical texts only (flag `positional`).', '',
         '### Quote key `k:`, quote hash and span', '',
         '- `span` = `{text_sha256, start, end}` in UTF-8 bytes of the node text: 0-based, end exclusive, on UTF-8 '
         'boundaries. Character offsets are converted only through `compiler/ids/spans.py`. A claim about the whole '
         'provision uses `[0, len)`.',
         '- `quote_sha256` = SHA-256 of the exact UTF-8 bytes `text[start:end]` (NFC, LF).',
         f'- `quote_key` = `k:` + `canon.digest("quote", [norm_text(quote)])` (hash form `{cn["HASH_ENCODING"]}`). '
         f'`norm_text`: NFC (Unicode {cn["UNICODE_VERSION"]}), every run of Unicode White_Space to one space, ends '
         'trimmed; case, punctuation, digits and diacritics kept.',
         '- A record whose span does not reproduce `quote_sha256` from the node with `text_sha256` is invalid.', '',
         '### Snapshot key `s:`', '',
         f'`s:` + `canon.digest("snapshot", ["{pk["SNAPSHOT_FORM"]}", level, unit, n] + sorted(label_path + "\\x1f" + '
         'text_sha256 for every row))`, `n` = the row count (`model.snapshot_key`). Path-free (a folder move keeps it), '
         'content-complete (any text or label change alters it), computable from any provisions table with `path` and '
         '`text_sha256`. A private corrected copy of a national unit gets its own snapshot and level and can never pass '
         'as the national index. The store\'s `snapshots` table also records `index_file_sha256` and `corpus_commit`.',
         '', f'### The `{m["SCHEMA"]}` record', '',
         'One per Lean theorem, Z3 check and counted error, written as canonical JSON (`canon.canonical_json`).', '',
         '| Field | Form | Need | Note |', '|---|---|---|---|',
         f'| `schema` | `{m["SCHEMA"]}` | required | |',
         f'| `artefact.kind` | {one_of(m["KINDS"])} (code) | required | |',
         '| `artefact.id` | text | required | full theorem name, `<smt sha256>#<check>` or error key |',
         '| `artefact.file`, `artefact.file_sha256` | `<repo>@<commit>:<path>`, 64 hex | required by the specification | '
         'not checked by `model.record_errors` |',
         f'| `store` | {hexkey("g")} | required | the release the keys were taken from |',
         '| `places` | non-empty list of places | required | a theorem that stands for several places lists every one; '
         'a counted error has exactly one `witness` |', '',
         'Fields of one place (required: `PLACE_REQUIRED` in `model.py`, code):', '',
         '| Field | Form | Need | Note |', '|---|---|---|---|']
    for k in m['PLACE_REQUIRED']:
        form, note = place_form.get(k, ('see the specification', ''))
        w.append(f'| `{k}` | {form} | required | {note} |')
    w += [f'| `{k}` | {form} | {need} | {note} |' for k, form, need, note in optional]
    marks = [re.sub(r'(?<![`\w])(<[^<>`\s]+>[^\s;`]*)', r'`\1`', ln.strip())
             for ln in docstring(PROV / 'gate.py').splitlines() if 'glc-prov:' in ln and '`' in ln]
    statuses = {mm[1]: mm[2] for mm in re.finditer(r'^\s+([A-Z]+)\s{2,}(.+)$', docstring(PROV / 'model.py'), re.M)}
    w += ['', 'In-file marks (from `gate.py`): ' + '; '.join(esc(re.sub(r'\s{2,}', ': ', x, count=1)) for x in marks)
          + '.', '', 'Resolution of a record, worst first (code): '
          + '; '.join(f'`{s}` ({esc(statuses.get(s, ""))})' for s in m['ORDER']) + '.', '',
          'The key store\'s occurrence rows (`provisions` table) carry, as read by `compiler/provenance/store.py` (code): '
          + ', '.join(f'`{c}`' for c in st['OCC_COLS']) + '. Its other tables are `registry`, `acts`, `aliases`, '
          '`snapshots` and `duplicates`; a release is a content-addressed manifest named by its `g:` key.', '']
    return w


def md_tables(text):
    """Every Markdown table of `text` as dict(head=nearest heading, cols, rows)."""
    out, head, cur = [], '', None
    for line in text.splitlines():
        if line.startswith('#'):
            head = line.lstrip('#').strip()
        if not line.startswith('|'):
            cur = None
            continue
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if cur is None:
            cur = dict(head=head, cols=cells, rows=[])
            out.append(cur)
        elif not set(''.join(cells)) <= set('-: '):
            cur['rows'].append(cells)
    return out


def profile_section(ts):
    names = {t['no']: t for t in ts}
    by_name = {t['name']: t for t in ts if t['name']}
    w = ['## Profiles (`schema/profiles`)', '',
         'A profile maps another tree format onto the core record types: it adds no record type of its own. Its '
         'fields are core fields (types and need as in the core tables) plus keys inside a node\'s `ext` map. '
         'Profiles are prose with mapping tables, not schema files.', '']
    for f in sorted(PROFILES.glob('*/README.md')):
        text = f.read_text(encoding='utf-8')
        title = re.search(r'^# (.+)$', text, re.M)
        pid = re.search(r'^# Profile `([^`]+)`', text, re.M)
        rel = f.relative_to(ROOT).as_posix()
        tabs = md_tables(text)
        writes = []
        for t in tabs:
            if t['cols'] and t['cols'][0].lower() == 'core table':
                for r in t['rows']:
                    no = re.search(r'\btable (\d+)\b', r[0])
                    word = re.match(r'[a-z_]+', r[0])
                    hit = (names.get(int(no[1])) if no else None) or (
                        by_name.get(word[0]) or by_name.get(word[0].rstrip('s')) if word else None)
                    if hit and hit not in writes:
                        writes.append(hit)
        w += [f'### {title[1] if title else f.parent.name}', '',
              f'[{rel}](../{rel})' + (f', profile `{pid[1]}`' if pid else '') + '. Sections: '
              + '; '.join(re.findall(r'^## (.+)$', text, re.M)) + '.', '']
        if writes:
            w += ['Writes core record types: ' + ', '.join(f'[{label(t)} ({t["no"]})]({anchor(t)})' for t in writes)
                  + '.', '']
        fields = {}
        for t in writes:
            for fd in t['fields']:
                fields.setdefault(fd['name'], (t, fd))
        for t in tabs:
            w += [f'Table under "{esc(t["head"])}":', '']
            cols = list(t['cols'])
            core_col = next((i for i, c in enumerate(cols) if c.lower() == 'core field'), None)
            if core_col is not None:
                cols.append('Core type, need')
            w += ['| ' + ' | '.join(cols) + ' |', '|' + '---|' * len(cols)]
            for r in t['rows']:
                r = r + [''] * (len(t['cols']) - len(r))
                if core_col is not None:
                    seen = []
                    for ident in re.findall(r'`([a-z_]+)', r[core_col]):
                        if ident in fields and ident not in seen:
                            seen.append(ident)
                    r = r + ['; '.join(f'`{i}` ({fields[i][0]["no"]}): {esc(fields[i][1]["type"])}, '
                                       f'{NEED.get(fields[i][1]["need"], fields[i][1]["need"])}' for i in seen) or '-']
                w.append('| ' + ' | '.join(r) + ' |')
            w.append('')
        ns = sorted({mm[1] for mm in re.finditer(r'\bext\.([a-z_]+)\b', text)})
        for n in ns:
            keys = set(re.findall(r'\bext\.' + n + r'\.([a-z_0-9]+)', text))
            for blob in re.findall(r'\bext\.' + n + r' = \{(.*?)\}', text, re.S):
                keys |= set(re.findall(r'(?:^|[{,]\s*)([a-z_]+):', blob))
            if keys:
                w += [f'Keys of `ext.{n}` named in the profile (held in the node\'s `ext` map, '
                      f'[table 3]({anchor(names[3])}), optional): ' + ', '.join(f'`{k}`' for k in sorted(keys)) + '.', '']
        ids = re.search(r'^## (?:\d+\. )?Identifiers\s*\n+(.+?)(?:\n\s*\n|\Z)', text, re.M | re.S)
        if ids:
            w += ['Identifiers: ' + esc(ids[1].strip()), '']
    return w


def render():
    ts = tables()
    w = ['# Schema reference', '',
         'Generated by `tools/schema_doc.py` from the schema files; do not edit by hand '
         '(`python3 -I tools/schema_doc.py > docs/SCHEMA.md`). Terms: [GLOSSARY](GLOSSARY.md).', '',
         '**Status.** The core record types in `schema/core` are a design written as text tables, one field a line '
         '(`name|type|R, O or C|meaning|example`), with a design note per type. They are not yet versioned, '
         'machine-readable schema files: no validator reads them. The verifier\'s harness copies their closed lists '
         'and required fields by hand (`compiler/tests/glcv/spec.py`), and some front ends hash the files into their '
         'tree keys as a build input, so any edit to them changes those keys. Turning them into versioned schema files '
         'is open work: no version, owner or date is set for it. Only the identity rows below already have versioned '
         'schema files (`identity/1`). The provenance keys and the `glc-prov/1` record are checked by code, with no '
         'schema file (marked section below). The profiles are prose with mapping tables.', '',
         'Contents: [core record types](#core-record-types-schemacore), '
         '[identity rows](#identity-rows-compilerschemaidentityv1), '
         '[provenance keys](#provenance-keys-and-the-glc-prov1-record-marked-section-summary-of-the-provenance-spec), '
         '[profiles](#profiles-schemaprofiles).', '']
    w += core_section(ts) + [''] + identity_section() + provenance_section() + profile_section(ts)
    return '\n'.join(w).rstrip('\n') + '\n'


if __name__ == '__main__':
    text = render()
    if sys.argv[1:] == ['--check']:
        ok = OUT.is_file() and OUT.read_text(encoding='utf-8') == text
        print('docs/SCHEMA.md is up to date' if ok else 'docs/SCHEMA.md is out of date: regenerate it')
        sys.exit(0 if ok else 1)
    sys.stdout.reconfigure(encoding='utf-8', newline='\n')
    sys.stdout.write(text)
