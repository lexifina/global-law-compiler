"""Per-unit line reading for the engine splitter, as the unit's index declares it (META.json "line_shim").
The held indexes of 16 units were built with a lane-local line reading (work/lanes/L19/shim.py, sha256
73da13a2f23c9a0b6ed35b45ca1c446cd2638c2a7c64c10c8042646515da84c2); trees must split those files the same way,
or stated counts cannot agree. Only the kinds the held indexes use are reproduced here:
  ko:     a markdown heading '## 제1조(목적)', '## 제5조의2(...)' starts an article;
  es_ord: 'Art. 3º.- ', 'ARTÍCULO 1°.- ' are classified as 'Art. 3.- ' (stored text unchanged).
  ko_addenda: the reading of work/lanes/L20b/ko.py (sha256 ab70e67e66752ea319fbfcf431134c091aef5f40ff6bb6b4d6d0ae3971c6ba4e),
          which built the Korean local indexes (their sch rows headed '부칙' come only from it): a preamble block,
          then each '## 제N조' line starts an article until the first '## 부칙' line; each '## 부칙' line starts one
          addenda block (sch:1, sch:2, ...) holding everything up to the next '## 부칙' line. This is not a
          classify_line swap: split_ko_addenda() returns the chunks, or None when a file has neither mark.
The reading is applied only for the duration of one split (reading(kind) context), then restored."""
import contextlib
import re

from lawlint.adapters import core as C   # noqa: E402

KINDS = ("ko", "es_ord", "ko_addenda")
_KO = re.compile(r"^\s*#{1,6}\s*제\s?(\d+)\s?조(?:의\s?(\d+))?\s*(.*)$")
_ES = re.compile(r"^(\s*(?:#{1,6}\s*)?(?:\*\*)?\s*art(?:[íi]culo|igo|\.)?\s{0,3}\d+)\s?[º°]", re.I)
_ES_SEP = re.compile(r"\s?[-–]\s")      # "Art. 1º - Fica": a dash separator after the glyph
_ES_REF = re.compile(r"^\s*art(?:[íi]culo|igo|\.)?\s{0,3}\d+\s?[º°]\.?\s*[-–]?\s*[a-zà-ý]")
_ES_BARE = re.compile(r"^(\s*(?:#{1,6}\s*)?(?:\*\*)?\s*art(?:[íi]culo|igo|\.)?\s{0,3}\d+)\s?[º°](?=\s+(?-i:[A-ZÀ-Ý]))", re.I)


# Line-start article marks with an ordinal glyph before the separator ("Artículo 1º.-",
# "Art. 2° -"); a unit with no line reading of its own is also read this way when any such
# line occurs, and the result is kept only if it reads more provisions (adapter.layout).
ES_ORD_LINE = re.compile(r"^\s*(?:#{1,6}\s*)?(?:\*\*)?\s*(?:Art[íi]culo|ART[ÍI]CULO|Artigo|ARTIGO|Art\.)\s{0,3}\d+\s?[º°]"
                         r"(?:\s?\.?\s?[-–]|\.?\s+(?=[A-ZÀ-Ý]))")
# The third form is "Art. 1º. Fica" (glyph, full stop, capital; decreto 42950/2003 of São Paulo).
# The second form is the Portuguese mark with the ordinal glyph and no separator ("Art. 1º As carreiras",
# "Artigo 2º O"): the engine splitter reads "Art. 10. Das" but not "Art. 1º As", so without this reading
# Art. 1º..9º fall into the gap before Art. 10 (decreto 61460/2022 of São Paulo).

def make(kind, orig):
    def f(line):
        if kind == "ko":
            m = _KO.match(line)
            if m:
                return "art", m.group(1) + (f"-{m.group(2)}" if m.group(2) else ""), m.group(3), "."
        elif kind == "es_ord" and ("º" in line[:40] or "°" in line[:40]):
            if _ES_REF.match(line):   # "art. 1º. do Decreto": a wrapped reference in lower case, no mark
                return None
            m = _ES_BARE.match(line)
            if m:   # Art. 1º As ...: the glyph is the only separator; read it as Art. 1. As ...
                line = m.group(1) + "." + line[m.end():]
            else:
                # "Art. 1º - Fica": the glyph stands for the full stop the engine reads as a separator;
                # without it a long first sentence ("Art. 1 - Fica ...", over 80 characters) starts no provision
                m = _ES.match(line)
                line = m.group(1) + ("." if _ES_SEP.match(line, m.end()) else "") + line[m.end():] if m else line
        return orig(line)
    return f


_KA_ART = re.compile(r"^##\s+(제\s*(\d+)\s*조(?:\s*의\s*(\d+))?)(.*)$")
_KA_ADD = re.compile(r"^##\s+부\s*칙(?=\s|\(|<|$)")


def split_ko_addenda(lines, start):
    """Chunks (path, label_raw, context, a, b; 0-based [a, b)) of lines[start:] in the ko_addenda reading."""
    marks, n = [(start, "pre", None)], 0
    for i in range(start, len(lines)):
        if _KA_ADD.match(lines[i]):
            n += 1
            marks.append((i, "sch:%d" % n, None))
        elif not n:
            m = _KA_ART.match(lines[i])
            if m:
                marks.append((i, "art:" + m.group(2) + ("-" + m.group(3) if m.group(3) else ""), m.group(1)))
    if len(marks) == 1:
        return None
    out = []
    for k, (i, path, label) in enumerate(marks):
        j = marks[k + 1][0] if k + 1 < len(marks) else len(lines)
        if path == "pre" and not "\n".join(lines[i:j]).strip():
            continue
        out.append(dict(path=[path], label_raw=label, context=[], a=i, b=j))
    return out


@contextlib.contextmanager
def reading(kind):
    """Swap the engine's classify_line for one call; unknown kinds raise (never a silent default)."""
    if not kind or kind == "ko_addenda":     # ko_addenda splits in split_ko_addenda, the engine reading stays
        yield
        return
    if kind not in KINDS:
        raise ValueError("line reading not reproduced: %r" % (kind,))
    orig = C.classify_line
    C.classify_line = make(kind, orig)
    try:
        yield
    finally:
        C.classify_line = orig


# These two unit series print article headings even after 부칙.  The undated
# markdown heading and its plain echo form one division, not two addenda.
_KR_ADD = re.compile(r"^(##\s+)?부\s*칙\s*(?:[<〈(【\[].*)?$")
_KR_PLAIN = re.compile(r'^(제\s*(\d{1,5})\s*조(?:\s*의\s*(\d{1,5}))?)\s*\([^()]{1,70}\)$')
_KR_CH = re.compile(r'^제\s*(\d+)\s*([장절])\s+(?:<삭제,?\s*[0-9. ]+>|'
                    r'(?:[^.。:;!?<>]|(?<=[가-힣])\.(?=[가-힣])){1,70}'
                    r'(?:\s*<(?:개정|신설|전문개정)?\s*[0-9. ]+(?:,[0-9. ]+)*>\]?)?)$')
_KR_LIST = re.compile(r"^(?:별표$|별표\s*_?\d+_|별지\s*제\d+호\s*서식_|"
                      r"\[별(?:표\s*\d+|지\s*제\d+호\s*서식)\]\s+\S)")
_KR_OMIT = re.compile(r"^제\s*\d+조(?:\s*및\s*제\d+조)?\s+(?:생략|삭제)$")


def kr_list_label(s):
    if s.startswith('['):
        return s.split(']', 1)[0] + ']'
    if m := re.match(r'별표\s*_\d+(?=_)', s):
        return m[0]
    return s.split('_', 1)[0]


def kr_units(lines, start):
    """Split on the printed hierarchy. Keep references in the article body."""
    ix = [i for i in range(start, len(lines)) if lines[i].strip()]
    articles = {i: m for i in ix if (m := _KA_ART.match(lines[i]))}
    if not articles:
        return None
    last = max(articles)
    # A heading immediately precedes the article or the section introducing
    # that article. A bare reference in a sentence is not such a heading.
    divs = {}
    after = None
    for i in reversed(ix):
        m = _KR_CH.fullmatch(lines[i].strip())
        if m and (after in articles or (m[2] == '장' and after in divs and divs[after][2] == '절')):
            divs[i] = m
        after = i
    chunks, ctx, marks = [], [], []
    add = annex = previous = 0

    def emit(i, path, label=None):
        if chunks:
            chunks[-1]['b'] = min(i, chunks[-1]['b'])
        chunks.append(dict(a=i, b=len(lines), path=path, label_raw=label, context=ctx))

    # Leave each division heading as a gap before its first child. If an
    # addendum has no body at all, retain the printed heading as a note.
    pending = None
    for i in ix:
        s = lines[i].strip()
        marker = _KR_ADD.fullmatch(s)
        chapter = divs.get(i) if not add else None
        if marker and not marker[1] and pending is not None and lines[pending].startswith('##'):
            echo = lines[pending][2:].strip()
            if re.fullmatch(r'부\s*칙', echo) or echo.startswith(s):
                continue
        table = i > last and _KR_LIST.match(s)
        # Some addenda use plain standalone captions; full lines only, from
        # article 1. Neither inline references nor the markdown echo reset it.
        if add and not annex and (plain := _KR_PLAIN.fullmatch(s)):
            num = int(plain[2])
            if ((pending is not None and num == 1) or (previous and num > previous)):
                articles[i] = plain
        if pending is not None:
            if marker or table:
                ctx = []
                emit(pending, ['note:addendum'])
            elif i not in articles and not _KR_OMIT.fullmatch(s):
                # An omission note below already owns its line. An empty sole
                # provision here would also claim the division's heading.
                emit(i, ctx + ['sole'])
            pending = None
        if chapter or marker:
            if chunks:
                chunks[-1]['b'] = min(chunks[-1]['b'], i)
            if marker:
                add += 1
                previous = 0
                ctx = [f'add:{add}']
                pending = i
            else:
                if chapter[2] == '장':
                    ctx = [f'chap:{chapter[1]}']
                else:
                    ctx = [c for c in ctx if c.startswith('chap:')] + [f'sect:{chapter[1]}']
                marks.append(i)
        elif i in articles:
            m = articles[i]
            previous = int(m[2]) if len(m[2]) <= 5 else 0
            addr = 'art:' + m[2] + ('-' + m[3] if m[3] else '')
            emit(i, (ctx if add else []) + [addr], m[1])
            if marks:
                chunks[-1]['division_marks'] = marks
                marks = []
        elif table:
            ctx = []
            annex += 1
            label = kr_list_label(s)
            emit(i, [f'ann:{annex}'], label)
        elif add and not annex and _KR_OMIT.fullmatch(s):
            emit(i, ['note:omission'])
        elif not chunks:
            emit(i, ['pre'])
    if pending is not None:
        ctx = []
        emit(pending, ['note:addendum'])
    return chunks


_VL_ART = re.compile(r'^###\s+((?:ART\.?\s+)?(ENIG ARTIKEL)\.?|ART\.?\s+([^#]+))$', re.I)
_VL_RANK = ('deel', 'titel', 'hoofdstuk', 'afdeling', 'onderafdeling', 'topic')
_VL_DIV = re.compile(r'^\[?(' + '|'.join(_VL_RANK[:-1]) + r')\b\s*([\w./-]*)', re.I)
_VL_INS = re.compile(r'^[“„«](?:hoofdstuk|afdeling|titel)\s+[\w/]+\.', re.I)


def vlg_units(lines, start):
    """Regional register: the whole ART rubric is printed on its own.

    Two hashes include free titles and empty divisions. Numbering of the
    rules printed as an attachment can restart after the enacting articles.
    Unmarked quotations indicated as inserted chapters are subordinate text.
    """
    ix = [i for i in range(start, len(lines)) if lines[i].strip()]
    articles = {i: m for i in ix if (m := _VL_ART.match(lines[i].strip()))}
    if not articles:
        return None
    chunks, levels = [], []
    annex = heading = 0
    quoted = False
    prev = ''

    def emit(i, path, label=None):
        if chunks:
            chunks[-1]['b'] = i
        chunks.append(dict(a=i, b=len(lines), path=path, label_raw=label,
                           context=[name for _, name in levels]))

    for i in ix:
        s = lines[i].strip()
        md = re.match(r'^#{2,3}\s+(.+)', s)
        if md:
            quoted = False
        elif _VL_INS.match(s) and re.search(r'luidt als volgt\s*:\s*(?:<br>)?$', prev, re.I):
            quoted = True
        text = md[1] if md else s.lstrip('“„«')
        level = _VL_DIV.match(text)
        if i in articles:
            m = articles[i]
            addr = 'sole' if m[2] else 'art:' + re.sub(r'\s+', '', m[3].rstrip('.')).lower()
            emit(i, ([f'annex_part:{annex}'] if annex else []) + [addr], m[1])
        elif md and re.match(r'\[?bijlage(?:n)?\b', text, re.I):
            levels = []
            annex += 1
            emit(i, [f'ann:{annex}'])
        elif md and re.fullmatch(r'aanhef\.?', text, re.I):
            levels = []
            emit(i, ['pre'])
        elif md or (quoted and level):
            heading += 1
            if not quoted:
                key = level[1].lower() if level else 'topic'
                rank = _VL_RANK.index(key)
                num = level[2].rstrip('.') if level else ''
                levels = [(r, name) for r, name in levels if r < rank]
                levels.append((rank, f'{key}:{num or heading}'))
            emit(i, [f'heading:{heading}'])
            if not quoted:
                chunks[-1]['division_marks'] = [i]
        elif quoted and re.match(r'Art\.\s*\d[\w./]*\.\s', s, re.I):
            emit(i, ['intro:1'])
        elif not chunks:
            emit(i, ['pre'])
        elif chunks[-1]['path'][0].startswith('heading:') and s != '<br>':
            emit(i, ['intro:1'])
        if quoted and re.search(r'[”»](?:\.|<br>)?$', s):
            quoted = False
        if s != '<br>':
            prev = s
    return chunks
