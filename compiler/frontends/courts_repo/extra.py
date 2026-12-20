"""Rows read from the Indian High Court texts beyond courts2's defaults (installed by run.install):
citations of decisions and of statutes (reporter and neutral forms), the docket row from the
case number printed in the file's own heading, and the printed numbers of numbered paragraphs.
Every value is a span or a string read from the decision's own text; Syrian candidates are recorded separately (see act_context)."""
import re

from courts_repo import overlap  # noqa: E402
from common.cited_as import cited_as as _cited_as, standard  # noqa: E402

# Decisions: SCC "(2004) 3 SCC 214", AIR "AIR 1973 SC 1461", SCC OnLine "2019 SCC OnLine Sikk 12",
# neutral "2023:DHC:1234", "2024 INSC 55". Statutes: "Section 438(1) of the Code ... Act",
# "Article 226 of the Constitution".
IN_CASE = re.compile(r"\(\d{4}\) \d+ SCC \d+|\bAIR \d{4} [A-Z][A-Za-z]* \d+|\b\d{4} SCC OnLine [A-Z][A-Za-z]+ \d+"
                     r"|\b\d{4}:[A-Z]{2,6}:\d+\b|\b\d{4} INSC \d+")
IN_LEG = re.compile(r"\b[Ss]ections? \d+[A-Z]?(?:\([0-9a-z]+\))* of the (?:[A-Z][A-Za-z .,]{1,60}?Act\b"
                    r"|(?:Code of (?:Criminal|Civil) Procedure|Indian Penal Code|Civil Procedure Code)\b(?:,? \d{4}\b)?)"
                    r"|\bArticles? \d+[A-Z]?(?:\([0-9a-z]+\))* of the Constitution")
PATTERNS = (("leg", IN_LEG), ("case", IN_CASE))
# Lebanese decisions (Arabic, lebanon-law): an article locator as printed. Cue المادة / مادة / المادتين /
# المادتان / مادتي / المواد (after one prefix letter و ف ب ك ل, or لل), optional رقم, an article number in
# Western or Arabic-Indic digits (bare or between slashes, /39/) or an ordinal word (الأولى ... العاشرة, optionally عشرة/عشر), optional مكرر,
# further numbers joined by و or a comma, an optional فقرة N. The act named after it is not read and the
# row stays unresolved (target not looked up); a number after "/" (a law number such as 659/2005) is not
# taken as an article. The tree and its keys do not depend on this module (spec_digests reads rules_lb).
LB_DIG = r"[0-9\u0660-\u0669]"
LB_END = r"(?![\w\u0660-\u0669])"
LB_SL = r"/\s?" + LB_DIG + r"+\s?/"  # a number printed between slashes: المادة /39/
LB_SL = r"(?:" + LB_SL + r"|\([ \t]?" + LB_DIG + r"+[ \t]?\))"
# A solid thousands grouping isn't an article list. Don't accept a prefix of a divided number.
LB_BOUND = r"(?![ \t]{0,3}/[ \t]{0,3}" + LB_DIG + r"|[,٬]" + LB_DIG + r"{3}\b)"
LB_NUM = r"(?:" + LB_SL + r"|" + LB_DIG + r"+" + LB_END + LB_BOUND + r")(?:\s?مكرر[ةا]?" + LB_END + r")?"
LB_MORE = (r"(?:\s{0,3}(?:[،,]\s{0,3}(?:و\s{0,2})?|و\s{0,2})(?:ال)?(?:مادة\s{1,3})?(?:" + LB_SL + r"|" + LB_DIG + r"+(?![\w\u0660-\u0669/]))"
           r"(?:\s?مكرر[ةا]?" + LB_END + r")?)*")
LB_PARA = r"(?:\s{1,3}(?:ال)?فقرة\s{0,3}(?:رقم\s{1,3})?" + LB_DIG + r"+" + LB_END + r")?"
LB_ORD = (r"(?:الأولى|الاولى|الثانية|الثالثة|الرابعة|الخامسة|السادسة|السابعة|الثامنة|التاسعة|العاشرة|الحادية)"
          r"(?:\s(?:عشرة|عشر))?" + LB_END)
LB_LEG = re.compile(r"(?<![^\W_وفبكل])(?:ال|لل)?(?:مادة|مادتين|مادتان|مادتي|مواد)(?:\s{1,3}رقم)?\s{1,3}"
                    r"(?:" + LB_NUM + LB_MORE + r"|" + LB_ORD + r")" + LB_PARA)
# Only the Lebanon penal shorthand licenses a packed N/N pair, never N/YYYY.
LB_PENAL = re.compile(r"(?<![^\W_وفبكل])(?:ال|لل)?(?:مادة|مادتي|مادتين) +\d{1,3}/\d{1,3} +عقوبات\b")
PATTERNS_LB = (("leg", LB_LEG),)
# Citation form (reference.cited_as): the common-law grammar of the literature test
# (compiler/tests/literature/test_reporter_cites.py; Practice Direction [2001] 1 WLR 194;
# the reporter table of reporters-db), plus the SCC OnLine reporter printed in India.
NEUTRAL = re.compile(
    r"^\[(?:19|20)\d\d\]\s+(?!(?:AC|QB|KB|Ch|WLR|CLR|SCR|SLR|SCC|SA)\b)[A-Z]{2,8}(?:\s+(?:Civ|Crim|Admin|Fam|Ch|QB|KB|Comm|Pat|TCC|IPEC))?\s+\d+\b"
    r"|^(?:19|20)\d\d\s+(?:SCC|INSC|ONCA|BCCA|ABCA|QCCA|FCA|FC|SKCA|NSCA|CSC)\s+\d+\b"
    r"|^(?:19|20)\d\d:[A-Z]{2,8}(?:-[A-Z]+)?:\d+\b")
_ABBR = (r"(?:U\.\s?S\.|S\.\s?Ct\.|L\.\s?Ed\.(?:\s?2d)?|F\.(?:\s?[234]d)?|CLR|S\.\s?C\.\s?R\.|SCR|SCC|SA|"
         r"WLR|AC|QB|KB|Ch|All\s+ER|SLR(?:\(R\))?|NWLR\s+\(Pt\.\s*\d+\))")
REPORTER = re.compile(
    # the bracketed year is kept as printed (misprints such as "(2202) 4 SCC 566" occur)
    r"^(?:[\[(]\d{4}[\])]\s+)?(?:\d+\s+)?" + _ABBR + r"\s+\d+\b"
    r"|^AIR\s+\d{4}\s+[A-Z][A-Za-z]*\s+\d+\b"
    r"|^(?:19|20)\d\d\s+\(\d+\)\s+SA\s+\d+"
    r"|^(?:19|20)\d\d\s+SCC\s+OnLine\s+[A-Z][A-Za-z]+\s+\d+\b")
DOCKET = re.compile(r"\b(?:No|Nos)\.\s*\d|\bAppeal\s+No\b", re.I)
CASE_NO = re.compile(rb"^case_no: \"([^\"\\\n]+)\"$", re.M)
PARA = re.compile(r"^(\d{1,3})\.(?=\s)")


def cited_as(raw):
    """The printed form of a decision citation found by IN_CASE."""
    return _cited_as(raw, standard(NEUTRAL, REPORTER), docket=DOCKET)


NEUTRAL_B = re.compile(rb"\b\d{4}:[A-Z]{2,6}:\d+\b")
PAGE = re.compile(r"\bPage \d+ of \d+\b", re.I)


def stamp_at(data, s, e):
    """The neutral number at [s, e) is printed as a stamp: on a "Neutral Citation" line, on a
    line with no word of three letters or more beside it (scan noise and "-DB" allowed), beside
    "Page N of M", or last on its line just before a blank line (a page break)."""
    a = data.rfind(b"\n", 0, s) + 1
    z = data.find(b"\n", e)
    z = len(data) if z < 0 else z
    line = data[a:z].strip().lower()
    rest = (data[a:s] + b" " + data[e:z]).decode("utf-8", "ignore")
    return (line.startswith(b"neutral citation") or not re.search(r"[^\W\d_]{3,}", PAGE.sub(" ", rest))
            or (not data[e:z].strip() and data[z:z + 2] == b"\n\n"))


FOOT_SAME = re.compile(rb"\s*\d{1,3}\s+")
FOOT_ALONE = re.compile(rb"\s*\d{1,3}\s*")
HEAD_BYTES = 3000


def note_row(data, s):
    """The match at s opens a numbered note row: its note number is earlier on the same line
    ("14 2026:SHC:13."), or alone on the line before when nothing precedes the match ("3\n 2024:DHC:1676")."""
    a = data.rfind(b"\n", 0, s) + 1
    if FOOT_SAME.fullmatch(data[a:s]):
        return True
    if data[a:s].strip() or a == 0:
        return False
    p = data.rfind(b"\n", 0, a - 1) + 1
    return bool(FOOT_ALONE.fullmatch(data[p:a - 1]))


def body_start(data):
    """Offset just after the front matter (0 when there is none)."""
    if data.startswith(b"---\n"):
        z = data.find(b"\n---\n", 4)
        return z + 5 if z > 0 else 0
    return 0


def own_numbers(data):
    """The decision's own neutral number(s), on positive evidence only: printed on a "Neutral
    Citation" line; or printed as a stamp (stamp_at) at least twice (one per page); or printed as a
    stamp in the first HEAD_BYTES of the body and not as a numbered note row. A neutral number in a
    list of notes or authorities (this court's or another's) printed once stays a citation."""
    nc, seen, head, b0 = set(), {}, set(), body_start(data)
    for m in NEUTRAL_B.finditer(data):
        s, e, v = m.start(), m.end(), m.group(0)
        a = data.rfind(b"\n", 0, s) + 1
        if data[a:e].strip().lower().startswith(b"neutral citation"):
            nc.add(v)
            continue
        if not stamp_at(data, s, e):
            continue
        seen[v] = seen.get(v, 0) + 1
        if s - b0 < HEAD_BYTES and not note_row(data, s):
            head.add(v)
    return nc | head | {v for v, k in seen.items() if k >= 2}


def own_number(data, s, e):
    """The neutral number at [s, e) is one this decision prints as its own stamp."""
    return data[s:e] in own_numbers(data)


def docket_span(data):
    """(start, end) of the case number of the front matter as printed in the text: first on the
    heading line ("# <court>, <case_no>, <date>"), else after the front matter, else in it. None
    when the front matter has no plain case_no."""
    m = CASE_NO.search(data)
    if not m:
        return None
    v = m.group(1).strip()
    if not v:
        return None
    end_fm = data.find(b"\n---", m.end())
    body = end_fm + 4 if end_fm >= 0 else m.end()
    h = data.find(b"\n# ", body)
    if h >= 0:
        line_end = data.find(b"\n", h + 1)
        line_end = len(data) if line_end < 0 else line_end
        i = data.find(v, h, line_end)
        if i >= 0:
            return i, i + len(v)
    i = data.find(v, body)
    if i >= 0:
        return i, i + len(v)
    i = m.start(1) + m.group(1).find(v)
    return i, i + len(v)


_VISUAL = {
    "ae-repo-federal-supreme": (re.compile(r"^(\d{1,3})-(?=\s+[^\d\s])"),
                                re.compile(r"^\(\s*(\d{1,3})\s*\.?\s*\)(?=\s*\.?\s*[^\W\d_])")),
    "qa-repo-qicdrc": (re.compile(r"^(?:(?:\d{1,2} +)?\ufffd{1,2} +(?=\.\d{1,3}\s*[ء-ي]))?(?:[\u064B-\u0652]\s+)?\.(\d{1,3})(?=\s*[^\W\d_]|$)"),
                        re.compile(r"^\.\s*([ivx]{1,5})(?=\s|[\u0600-\u06ff]|$)"),
                        re.compile(r"^([ivx]{1,5})\.(?=\s|$)"),
                        re.compile(r"^(?P<latin>[a-z])\.(?=\s|$)"),
                        re.compile(r"^\(([ء-ي])\)(?=\s|$)"),
                        re.compile(r"^\)([ء-ي])\((?=\s|$)"),
                        re.compile(r"^(\d{1,3})\.(?=\s|[a-zA-Z])"),
                        re.compile(r"^(\d{1,3})\.?-(?=\s*[A-Za-z])")),
    # Court of Cassation principles under "## المبادئ": "1- ...", "2- ..." and the headnotes "( 1 ) ..."
    "qa-repo-cassation": (re.compile(r"^(\d{1,3})\s?-(?=\s+[^\d\s])"),
                          re.compile(r"^\(\s?(\d{1,3})\s?\)(?=\s*[^\W\d_])")),
}
_NOTE_OK = {"ae-repo-federal-supreme", "qa-repo-cassation"}
# a QICDRC line that carries an order title and then its first numbered item: "الأمر القضائي .1..."
_SEED = {"qa-repo-qicdrc": re.compile(r"^(?:الأمر\s*القضائي|ORDER|Order)\s+\.1(?=\s*[^\W\d_])")}


def _visual_labels(nodes, blobs, court):
    """Only adjacent candidates in ascending runs; wrapped lines may intervene. A line with an
    order title before its inline item 1 starts a run but keeps no label itself."""
    for pattern in _VISUAL.get(court, ()):
        _visual_run(nodes, blobs, court, pattern)
    if court == 'qa-repo-qicdrc':
        _arabic_addresses(nodes, blobs)


_QIC_DOTTED = re.compile(r"^(\.[1-9]\d{0,2}(?:\.[1-9]\d{0,2}){0,3})(?=\s*[ء-ي])")


def _arabic_addresses(nodes, blobs):
    """RTL order item 1 can stand alone. A compound visual number needs
    another member of its printed hierarchy or the next top-level item."""
    from courts_repo.rules_qa import title_form
    order, prior, first = False, None, None
    for index, node in enumerate(nodes):
        if not node.get('segments') or node['kind'] not in ('heading', 'paragraph'):
            if node['kind'] != 'note':
                order, prior, first = False, None, None
            continue
        t, a, z, _ = node['segments'][0]
        head = blobs[t][a:min(a+80, z)].decode('utf-8', 'ignore')
        if node['kind'] == 'heading':
            order = z-a <= 80 and title_form(head).rstrip(':') in (
                'الأمرالقضائي', 'الأمر', 'الأمرالقضائيلإعطاءالإذنبالاستئناف')
            prior = None
            continue
        if m := _VISUAL['qa-repo-qicdrc'][0].match(head):
            if m[1] == '1':
                if order:
                    node.update(label_raw=m[0], label_source='text')
                # A single order followed by a fresh numbering of the
                # reasons, possibly separated by a title or page marker.
                if first and index <= first[0]+3:
                    first[1].update(label_raw=first[2], label_source='text')
                    node.update(label_raw=m[0], label_source='text')
                first = (index, node, m[0]) if prior is None else None
            else:
                first = None
        order = False
        if not (m := _QIC_DOTTED.match(head)):
            continue
        path = tuple(map(int, m[1][1:].split('.')))
        if prior:
            prev, label, p = prior
            common = 0
            for x, y in zip(p, path):
                if x != y:
                    break
                common += 1
            down = common == len(p) and len(path) > common and path[common] == 1
            sibling = (common < min(len(p), len(path)) and path[common] == p[common]+1
                       and (common > 0 or len(path) == 1))
            if down or sibling:
                if len(p) > 1:
                    prev.update(label_raw=label, label_source='text')
                if len(path) > 1:
                    node.update(label_raw=m[1], label_source='text')
        prior = node, m[1], path


_ROMAN = "i ii iii iv v vi vii viii ix x xi xii xiii xiv xv xvi xvii xviii xix xx".split()


AR_LETTERS = 'أبجدهوزحطيكلمنسعفصقرشتثخذضظغ'


def _visual_run(nodes, blobs, court, pattern):
    seed = _SEED.get(court)
    previous = outer = None
    for node in nodes:
        kind = node["kind"]
        # Page furniture and subheadings do not restart numbered reasons.
        if court == "qa-repo-qicdrc" and kind in ("heading", "note"):
            continue
        # A signature line can be extracted before the last numbered
        # reason; the sequence check below still requires N+1.
        if court == "qa-repo-qicdrc" and kind == "signature" and pattern is _VISUAL[court][0]:
            continue
        if kind != "paragraph" and not (kind == "note" and court in _NOTE_OK):
            previous = outer = None
            continue
        if not node.get("segments"):
            previous = None
            continue
        t, s, e, _ = node["segments"][0]
        head = blobs[t][s:min(e, s + 32)].decode("utf-8", "ignore")
        if node.get("label_raw"):
            # A lettered or roman sublist can occur between consecutive
            # compact numbered items. Keep its labels and the outer sequence.
            if (court == 'qa-repo-qicdrc' and pattern in _VISUAL[court][-2:]
                    and not any(c.isdecimal() for c in node['label_raw'])):
                continue
            previous = None
            continue
        if seed and seed.match(head) and pattern is _VISUAL[court][0]:
            previous = None, None, 1
            continue
        match = pattern.match(head)
        if not match:
            continue
        if match[1].isdecimal():
            number = int(match[1])
        elif match.lastgroup == 'latin':
            number = ord(match[1])
        elif match[1] in AR_LETTERS:
            number = AR_LETTERS.index(match[1]) + 1
        elif match[1] in _ROMAN:
            number = _ROMAN.index(match[1]) + 1
        else:
            continue
        # Damaged RTL gutters can pull the day of a date before the
        # paragraph number. Leave it in the same span, outside the label.
        printed = match[0]
        if court == 'qa-repo-qicdrc' and '\ufffd' in printed:
            printed = printed[printed.index('.'):]
        if previous:
            prior, raw, value = previous
            if number == value + 1 and (prior is None or prior["kind"] == kind):
                if prior is not None:
                    prior.update(label_raw=raw, label_source="text")
                node.update(label_raw=printed, label_source="text")
            elif (court == "qa-repo-qicdrc" and pattern is _VISUAL[court][0] and number == 1
                    and value > 1 and prior is not None and prior.get("label_raw")):
                # A quoted list restarts at 1 inside an outer numbered reason.
                outer = previous
            elif (outer is not None and number == outer[2] + 1 and value < number
                    and outer[0]["kind"] == kind):
                node.update(label_raw=printed, label_source="text")
                outer = None
        previous = node, printed, number


def amend(out, before):
    """Add docket, cited_as and paragraph labels to the rows emit added after the counts in before;
    drop neutral matches that are the decision's own printed number. Returns how many were dropped."""
    blobs, own = out.get("_blobs", {}), 0
    dec = out["decision"][before.get("decision", 0):]
    for d in dec:
        th = out["text"][-1]["text_sha256"]
        data = blobs[th]
        sp = docket_span(data)
        if sp:
            out.setdefault("docket", []).append(dict(decision=d["decision_id"], role="lead",
                                                     number_raw=[th, sp[0], sp[1]]))
        refs, kept, mine = out.get("reference", []), [], {}
        for r in refs[before.get("reference", 0):]:
            if r.get("cited_as") is not None:
                t, s, e = r["span"]
                r["cited_as"] = cited_as(blobs[t][s:e].decode("utf-8"))
                if r["cited_as"] == "neutral":
                    if t not in mine:
                        mine[t] = own_numbers(blobs[t])
                    if blobs[t][s:e] in mine[t]:
                        own += 1; continue
            if (d.get("court_id") or "").startswith("sy-repo-") and r.get("ext", {}).get("type") == "leg":
                from courts_repo import act_context
                act_context.annotate(r, blobs[r["span"][0]])
            kept.append(r)
        refs[before.get("reference", 0):] = kept
        nodes = out["node"][before.get("node", 0):]
        _visual_labels(nodes, blobs, d.get("court_id"))
        for n in nodes:
            if n["kind"] != "paragraph" or n.get("label_raw"):
                continue
            t, s, e, _ = n["segments"][0]
            m = PARA.match(blobs[t][s:min(e, s + 8)].decode("utf-8", "ignore"))
            if m:
                n["label_raw"], n["label_source"] = m.group(1) + ".", "text"
    return own


def wrapped(out, before):
    """Lebanon: the typesetter wrapped just after the article cue. Cite the
    common reasoning node, never extend a leaf's extent across its sibling."""
    import hashlib
    nodes = out['node'][before.get('node', 0):]
    parents = {n['node_key'] for n in nodes if n['kind'] == 'reasoning'}
    added = 0
    for u, v in zip(nodes, nodes[1:]):
        if not (u['kind'] == v['kind'] == 'paragraph' and u['parent_key'] == v['parent_key']
                and u['parent_key'] in parents):
            continue
        t, a, e, _ = u['segments'][0]
        _, b, z, _ = v['segments'][0]
        data = out['_blobs'][t]
        if data[e:b] not in (b'\n\n', b'\r\n') or not data[a:e].endswith('مادة'.encode()):
            continue
        text = data[max(a, e-28):min(z, b+240)].decode('utf8', 'ignore')
        m = LB_LEG.search(text)
        if not m or '\n' not in m[0]:
            continue
        start = e - len(m[0].splitlines()[0].encode())
        end = start + len(m[0].encode())
        if not (a <= start < e < b < end <= z and data[start:end] == m[0].encode()):
            continue
        rid = hashlib.sha256(f"{u['tree_id']}|{start}|{end}".encode()).hexdigest()[:20]
        out.setdefault('reference', []).append(dict(
            ref_id='ref:' + rid, from_key=u['parent_key'], span=[t, start, end], role='citation',
            temporal_mode='unstated', resolution='ambiguous', basis='rule',
            explanation='Wrapped article number; target work not established',
            ext={'type': 'leg', 'holdings_checked': False}))
        added += 1
    return added


def wrap(emit):
    def emit_in(out, minter, run, rec, src, rules):
        if rec['court_id'].startswith('cjeu-cellar-'):
            return rules.emit(out, minter, run, rec, src)
        before = {k: len(v) for k, v in out.items() if isinstance(v, list)}
        tid, st = emit(out, minter, run, rec, src, rules)
        st["own_numbers"] = amend(out, before)
        st["references"] -= st["own_numbers"]
        if rec["court_id"].startswith("lb-repo-"):
            st["references"] += wrapped(out, before)
        st["dockets"] = len(out.get("docket", [])) - before.get("docket", 0)
        if rec["court_id"].startswith("cn-repo-spc-"):
            rules.amend(out["decision"][-1], out["node"][before.get("node", 0):], out["_blobs"], rec, src)
        dup = overlap.mark(out, before, rec)
        if dup:
            st["duplicate_of"] = dup
        return tid, st
    emit_in.wrapped = emit
    return emit_in
