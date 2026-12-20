"""Section rules for the Supreme People's Court decisions held in the china-law repository (actfile layout,
folder 案例/): the Gazette judgments (最高人民法院公报/) and the guiding cases (指导性案例/最高人民法院/).

Gazette file: a front matter block (title, case_no, court, doc_type, decided, gazette, source, original), the
title line "# ...", an optional note "（本案经最高人民法院审判委员会...讨论决定）", the document name
"最高人民法院...判决书/裁定书/决定书/...", the case number "（YYYY）...号", the party lines, then the text.
Header: everything before the facts (front matter and party lines are notes, kept as published; the title and the
document name are headings). Facts: from the first unit after the case number that is not shaped as a party line. Reasoning: from the first unit that
opens "本院...认为" (or 最高人民法院, 本委员会, 本会, 本院赔偿委员会). Operative part: from the first later unit
ending "如下：" / "判决：" / "裁定：" / "决定：". Signatures: the trailing run of bench titles (审判长, 审判员,
代理审判员, 人民陪审员, 法官助理, 书记员, ... as printed, letter-spaced or not) and the date line.

Guiding case file: a front matter block (number, title, batch, issuer, issued, keywords, status, source), the
line "指导案例N号" / "指导性案例N号", the title (one or two units), the note "（...讨论通过...发布）", the keyword
heading and note, then units headed by one of the fixed headings 裁判要点 相关法条 基本案情 裁判结果 裁判理由 执行实施要点
执行结果 执行理由. Header: everything before 基本案情. Facts: 基本案情. Operative part: 裁判结果 / 执行结果.
Reasoning: 裁判理由 / 执行理由. The closing note "（生效裁判审判人员：...）" is a signature.
No party rows (party lines stay header notes as published); no official ids are read."""
import re
from courts2.common import sections_from_starts

MODE = "block"
DOC = re.compile(r"^(?:最高人民法院.{0,20}|(?:赔偿委员会)?国家赔偿)(判决书|裁定书|决定书|调解书|通知书)\s*(?:[（(]摘要[）)])?$")
CASE_NO = re.compile(r"^[（(]\s*\d{4}\s*[）)].{1,40}号(?:之[一二三四五六七八九十]+)?$")
PARTY = re.compile(r"^[^，。：:（(]{0,12}(人|机关|单位|代表|负责人|罪犯|被告|原告)(（[^）]{0,30}）)?[：:，]|^(法定代表人|负责人|代表人)")
RS = re.compile(r"^(?:(?:对于|关于)[^：:]{0,32}[。，]本院认为[：:]|(本院|最高人民法院|本委员会|本会|本院赔偿委员会)[^，。：]{0,12}(?:认为|经复核确认))")
OP = re.compile(r"(如下|判决|裁定|决定)\s*[：:]$")
ROLE = re.compile(r"先?(审\s*判\s*长|审\s*判\s*员|代\s*理\s*审\s*判\s*员|人\s*民\s*陪\s*审\s*员|法\s*官\s*助\s*理"
                 r"|书\s*记\s*员|代\s*理\s*书\s*记\s*员|技\s*术\s*调\s*查\s*官|实\s*习\s*助\s*理)")
STAMP = re.compile(r"二\s*[〇○零0OＯ]\s*[〇○零0OＯ一二三四五六七八九十\s]{1,6}年[\s一二三四五六七八九十]{1,5}月"
                  r"[\s一二三四五六七八九十]{1,7}日")
SIG = re.compile(r"^\s*" + ROLE.pattern)
DATE = re.compile(r"^\s*" + STAMP.pattern + r"\s*$")
_TAIL = re.compile(ROLE.pattern + '|' + STAMP.pattern)
GNO = re.compile(r"^指导性?案例\s*\d+\s*号$")
GH = {"裁判要点": None, "相关法条": None, "执行实施要点": None, "基本案情": "facts", "裁判结果": "operative_part",
      "执行结果": "operative_part", "裁判理由": "reasoning", "执行理由": "reasoning", "关键词": None}
BENCH = re.compile(r"^[（(]生效裁判审判人员[：:].*[）)]$", re.S)
TYPES = (("判决书", "judgment"), ("裁定书", "order"), ("决定书", "order"), ("调解书", "order"), ("通知书", "order"))


def _fm_end(us):
    """Index of the unit that closes the front matter (block mode: unit 0 when it opens and closes with ---)."""
    if us and us[0][2].startswith("---") and us[0][2].rstrip().endswith("---") and len(us[0][2]) > 6:
        return 0
    return None


def _doc_type(src):
    m = re.search(rb'^doc_type:\s*"([^"\n]*)"', src[:4000], re.M)
    return m.group(1).decode("utf-8") if m else ""


def decision_type(src):
    """judgment for a 判决书, order for a 裁定书 / 决定书 / 调解书 / 通知书 (doc_type of the front matter);
    other otherwise (the guiding cases are edited case reports)."""
    dt = _doc_type(src)
    for w, t in TYPES:
        if dt.endswith(w):
            return t
    return "other"


def _guiding(us):
    return len(us) > 1 and bool(GNO.match(us[1][2].strip()))


def classify_guiding(us):
    n = len(us)
    starts, heads = [(0, "header")], set()
    for i in range(2, n):
        t = us[i][2].strip()
        if t in GH or t in ("关键词：", "关键词:"):
            heads.add(i)
            if GH.get(t):
                starts.append((i, GH[t]))
    secs = sections_from_starts(n, starts)
    labels, title = [], True
    for i, (s, e, t) in enumerate(us):
        sec = secs[i]
        if i == 0:
            k = "note"
        elif i == 1 or i in heads or (sec == "header" and t.startswith("关键词")):
            k = "heading"
        elif sec == "header" and title and not t.startswith(("（", "(", "关键词")):
            k = "heading"
        elif i == n - 1 and BENCH.match(t.strip()):
            k = "signature"
        else:
            k = "note" if sec == "header" else "paragraph"
        if i > 1 and t.startswith(("（", "(", "关键词")):
            title = False
        if i in heads:
            title = False
        labels.append((sec, k))
    return labels


def starts_gazette(us):
    """(title, doc, case number, facts, reasoning, operative, first signature) unit indices or None."""
    n = len(us)
    hd = 1 if n > 1 and us[1][2].startswith("# ") else None
    lo = (hd or 0) + 1
    doc = next((i for i in range(lo, min(n, lo + 3)) if DOC.match(us[i][2].strip())), None)
    cn = next((i for i in range((doc or lo - 1) + 1, min(n, (doc or lo) + 3)) if CASE_NO.match(us[i][2].strip())), None)
    top = max(x for x in (hd, doc, cn, 0) if x is not None)
    fs = next((i for i in range(top + 1, n) if not PARTY.match(us[i][2])), None)
    rs = next((i for i in range(fs or top + 1, n) if RS.match(us[i][2])), None)
    # The closing words of the reasons can introduce the order on the same line.
    op = next((i for i in range(rs or fs or top + 1, n) if OP.search(us[i][2].strip())), None)
    if op is not None and op == rs:
        op = op + 1 if op + 1 < n else None
    sg = n
    floor = max(x for x in (fs, rs, op, top) if x is not None)
    while sg - 1 > floor and (SIG.match(us[sg - 1][2]) or DATE.match(us[sg - 1][2])):
        sg -= 1
    return hd, doc, cn, fs, rs, op, (sg if sg < n else None)


# A single printed block can carry a complete numbered list. A decimal, a
# cross-reference to an item or an isolated number is not a boundary.
_DIGITS = '一二三四五六七八九十'
# An item can open with a year (2.2001年...). A three-digit number in
# brackets is a class or a code, not an item. Items can be named by
# their bracketed number at the head of a list (（一）项下...). Items can
# close with a half bracket (1）...) or carry a two-level number
# (1.1、...); the second level runs within its first-level number.
LABEL = re.compile(r'(?:([一二三四五六七八九十]{1,3}|\d{1,3})、|[（(]([一二三四五六七八九十]{1,3}|\d{1,2})[）)](?:(?![项款条])|(?=项下))'
                   r'|(\d{1,3})(?:[.．\ue010]|“\.)(?!(?!(?:19|20)\d\d年)\d)'
                   r'|(\d{1,2})[）)](?![项款条])|(\d{1,2}[.．]\d{1,2})、)')
# A reporting clause can end with a comma or a verb rather than a
# colon. Admit only item one there, and still require a sibling.
_FIRST = (r'(?:(?<=[，,即])|(?<=支付)|(?<=包括)|(?<=要求)|(?<=决定)|(?<=结合)|(?<=请求)|(?<=证据)|(?<=其中))'
          r'\s*(?=[（(]?[一1](?:[）)、.．\ue010]|“\.))')
_MARK = re.compile(r'(?:^|(?<=[。：:；;！？”」』】\]\ue008“「『…])|(?<=\.\.\.)|'
                   r'(?<=[；;])(?:或|和|以及)|(?<=[）)])(?<![一二三四五六七八九十\d][）)])|(?<=元)[，,\s]|' + _FIRST + r')\s*(?=' + LABEL.pattern + ')')
# Keep a self-contained quotation's sequence local. Consecutive
# quotations without intervening text can be consecutive items.
_QUOTE = re.compile(r'(?:“[^“”]*”)+|(?:「[^「」]*」)+|(?:『[^『』]*』)+')
_ORDER = re.compile(r'(?:判决|裁定|决定)如下\s*[：:]\s*(?=\S)')


def ordinal(s):
    if s.isdecimal():
        return int(s)
    tens, sep, ones = s.partition('十')
    if sep and len(tens) <= 1 and len(ones) <= 1:
        return ((_DIGITS.index(tens)+1 if tens else 1)*10
                + (_DIGITS.index(ones)+1 if ones else 0))
    return _DIGITS.index(s)+1 if len(s) == 1 else -1


def _marks(t, following):
    # 一、二审 denotes both instances, e.g. the costs of both trials.
    # Read it as item one only at the head of a list with an attested
    # item two; a further 一、二审 inside item one is not a restart.
    if '一、二审' not in t:
        yield from _MARK.finditer(t)
        return
    seq = [m for m in _MARK.finditer(t) if m[1]]
    first = seq[0].end() if seq else None
    after = next((m[1] for m in seq[1:] if not t.startswith('一、二审', m.end())), None)
    second = after == '二' if after else following.startswith('二、')
    introduced = first is not None and (not first or t[:first].rstrip().endswith(
        ('：', ':', '“', '称，', '认为，', '理由，')))
    for m in _MARK.finditer(t):
        if not t.startswith('一、二审', m.end()) or (introduced and first == m.end() and second):
            yield m


def _across_blocks(us, j, pos, i, end):
    # Longer items have internal paragraph breaks. Require an explicit
    # introduction, plus a fresh paragraph or separator for the sibling.
    if i - j == 1:
        return True
    if i - j > 20:
        return False
    lead = us[j][2][:pos].rstrip()
    if not lead.endswith(('：', ':', '“', '「', '『', '…', '...', '认为，', '称，')):
        return False
    if end and not us[i][2][:end].rstrip().endswith(('；', ';')):
        return False
    return not any(t in GH or DOC.match(t) or RS.match(t) or SIG.match(t)
                   for _, _, t in us[j+1:i])


def expand(us, start, order_from=None, guiding=False, signatures=()):
    """Split at corroborated labels, or at the final order after the reasons.

    Keep outer label streams distinct from inner ones; carry to a neighbouring
    block but not across unrelated text. Use original offsets before keying.
    """
    last, cuts = {}, {}
    if guiding:
        # As in the standalone variant, keep the keyword heading separate.
        for j in range(start, min(10, len(us))):
            m = re.match(r"关键词[：:]?\s*(?=\S)", us[j][2])
            if m:
                cuts[j] = {m.end()}
                break
    for i in range(start, len(us)):
        t = us[i][2]
        if order_from is not None and i >= order_from:
            for m in _ORDER.finditer(t):
                cuts.setdefault(i, set()).add(m.end())
        if i in signatures:
            # Tail roles and a written date can run together without spaces.
            # Restrict this to the established closing block, not references
            # to judges in the body or descriptions of earlier proceedings.
            cuts.setdefault(i, set()).update(m.start() for m in _TAIL.finditer(t))
            continue
        preceding = None
        quotes = _QUOTE.finditer(t)
        quote = next(quotes, None)
        inner = {}
        for m in _marks(t, us[i+1][2] if i+1 < len(us) else ""):
            raw = next(x for x in m.groups() if x)
            while quote and quote.end() <= m.end():
                quote = next(quotes, None)
            scope = quote.start() if quote and quote.start() < m.end() else None
            stream = last if scope is None else inner
            if m.lastindex == 5:
                major, _, minor = re.split(r'([.．])', raw)
                key, num = (5, int(major), scope), int(minor)
            else:
                key = (m.lastindex, raw.isdecimal(), scope)
                num = ordinal(raw)
            # A publisher can change punctuation in a single Chinese
            # sequence. Require adjacent ordinals in this very block;
            # an intervening nested sequence cancels this extra witness.
            if (preceding and not key[1] and not preceding[0][1]
                    and preceding[0][2] == scope and preceding[0] != key and 1 <= preceding[1] == num-1):
                cuts.setdefault(i, set()).update((preceding[2], m.end()))
            preceding = key, num, m.end()
            if key in stream:
                j, prev, n = stream[key]
                if n >= 1 and num == n+1 and (i == j or _across_blocks(us, j, prev, i, m.end())):
                    cuts.setdefault(i, set()).add(m.end())
                    cuts.setdefault(j, set()).add(prev)
            stream[key] = (i, m.end(), num)
    out = []
    for i, (s, e, text) in enumerate(us):
        if i not in cuts:
            out.append((s, e, text))
            continue
        a, pos = s, 0
        for end in sorted(cuts[i] | {len(text)}):
            part = text[pos:end]
            body = part.rstrip()
            if body:
                out.append((a, a+len(body.encode()), body))
            pos, a = end, a+len(part.encode())
    us[:] = out


def closings(us, start, sg):
    """One published report can contain multiple signed dispositions.

    Keep one report identity. A fresh document heading directly following
    a bench run ends the first instrument, not just one paragraph of it.
    """
    ends = set(range(sg, len(us))) if sg is not None else set()
    headings = set()
    for j in range(start, len(us)):
        if not DOC.match(us[j][2]):
            continue
        i = j
        while i > start and (SIG.match(us[i-1][2]) or DATE.match(us[i-1][2])):
            i -= 1
        if j-i >= 2 and any(SIG.match(us[q][2]) for q in range(i, j)):
            ends.update(range(i, j))
            headings.add(j)
    return ends, headings


def _join_bare(us, data, start):
    # A printed number can stand alone with its item in the next block
    # (3.\n\n...). Keep it with the text it numbers.
    i = start
    while i < len(us) - 1:
        s, e, t = us[i]
        m = LABEL.fullmatch(t.strip())
        nxt = us[i+1][2]
        if m and not LABEL.match(nxt) and not (DOC.match(nxt) or RS.match(nxt) or SIG.match(nxt) or nxt in GH):
            e2 = us[i+1][1]
            us[i:i+2] = [(s, e2, data[s:e2].decode('utf-8'))]
        i += 1


def classify(us, data, rec):
    n = len(us)
    if _fm_end(us) is None:
        return dict(labels=[("body", "paragraph")] * n, official_ids=[], parties=[])
    if _guiding(us):
        expand(us, 3, guiding=True)
        return dict(labels=classify_guiding(us), official_ids=[], parties=[], opinion_type="unspecified")
    hd, doc, cn, fs, rs, op, sg = starts_gazette(us)
    if fs is not None:
        expand(us, fs, rs, signatures=closings(us, fs, sg)[0])
        n = len(us)
        hd, doc, cn, fs, rs, op, sg = starts_gazette(us)
    _join_bare(us, data, fs or n)
    n = len(us)
    hd, doc, cn, fs, rs, op, sg = starts_gazette(us)
    endings, headings = closings(us, fs or n, sg)
    extra_report = min(headings, default=n)
    secs = sections_from_starts(n, [(0, "header"), (fs, "facts"), (rs, "reasoning"), (op, "operative_part")])
    labels = []
    for i, (s, e, t) in enumerate(us):
        sec = secs[i]
        if sec == "header":
            labels.append((sec, "heading" if i in (hd, doc) else "note")); continue
        # Do not extend the first order over the following instrument.
        kind = "heading" if i in headings else "signature" if i in endings else "paragraph"
        labels.append(("body" if i >= extra_report else sec, kind))
    return dict(labels=labels, official_ids=[], parties=[], opinion_type="unspecified")


def amend(d, nodes, blobs, rec, src):
    """Preserve a report's issue date/status separately from the court's judgment date.

    A notice retiring the published guidance does not remove the underlying decision.
    Keep the core row under the decision extension, not a source-withdrawal marker.
    """
    from compiler.ids.tombstone import tombstone
    ext = d.setdefault('ext', {})
    ext.update(rec['report'])
    if d['court_id'] == 'cn-repo-spc-guiding':
        d['held_form'] = 'summary'
        if ext.get('status') == '不再参照':
            m = re.search(r'法〔\d{4}〕\d+号', ext.get('withdrawn_by', ''))
            ext['guidance_tombstone'] = tombstone(
                d['expression'], 'expression', ext['withdrawn'], '2026-12-16T12:57:10Z',
                'publisher', 'removed', m[0] if m else None, True)
    elif re.search(r'^最高人民法院.{0,30}[（(]摘要[）)]\s*$', src.decode('utf-8'), re.M):
        d['held_form'] = 'summary'
    ambiguous = None
    for n in nodes:
        if n['kind'] in ('note', 'paragraph'):
            th, s, e, _ = n['segments'][0]
            t = blobs[th][s:e].decode('utf-8')
            if t.startswith('一、二审'):
                if ambiguous is None:
                    # Use the original blocks, before the adjacent evidence
                    # was separated by a cut. Offsets are in source bytes.
                    from courts2.common import units
                    orig = units(src, MODE)
                    ambiguous = {a + len(body[:m.end()].encode())
                                 for i, (a, _, body) in enumerate(orig) if '一、二审' in body
                                 for m in _marks(body, orig[i+1][2] if i+1 < len(orig) else '')
                                 if body.startswith('一、二审', m.end())}
                if s not in ambiguous:
                    continue
            m = LABEL.match(t)
            if m:
                n.update(label_raw=m[0], label_source='text')
