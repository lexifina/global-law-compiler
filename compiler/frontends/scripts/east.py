"""East Asian print streams. Read both Markdown display lines and plain lines.

The label parser identifies a prefix, not necessarily a boundary. Here we test
what follows it and bind repeated displays, contents entries, scopes and lists
before assigning any keys. All returned starts are offsets in the input bytes.
"""
import re
import unicodedata

from ..common.cjk_numerals import read_japanese_item
from . import hook
from .labels import Label
from .numerals import number

JA, KO, HANS, HANT = 'ja-Jpan/1', 'ko-Kore/1', 'zh-Hans/1', 'zh-Hant/1'
GIDS = (JA, KO, HANS, HANT)
HAN = '〇零一二三四五六七八九十百千万萬廿壱弐参拾'
NUM = rf'[\d{HAN}]+'
_J_DATE = re.compile(r'^[（(]\s*(?:明治|大正|昭和|平成|令和|同年)')
_J_TWIN = re.compile(rf'^Art\.\s*\d+(?:-\d+)*\s*—\s*(第{NUM}条(?:の{NUM})*)')
_J_COMMAND = re.compile(rf'^(?:第{NUM}[項号](?:の{NUM})*)*(?:中(?=「|第|同|次|、|[（(])|を(?:次|削|第|改|同))')
_J_ANN_NUM = re.compile(rf'^\s*(?:[（(](?:その)?{NUM}[)）]|その\s*{NUM}(?:の{NUM})*)')
# In the reverse order, the ordinal precedes the form marker. The
# continuation number can fall on either side of that marker.
_J_FORM = re.compile(rf'(?:別\s*記\s*)?第\s*{NUM}\s*号(?:\s*の\s*{NUM})?'
                     rf'\s*様\s*式(?:\s*の\s*{NUM})?')
_J_PART = re.compile(r'\s*(?:([甲乙丙丁戊己庚辛壬癸])|[（(]([甲乙丙丁戊己庚辛壬癸])[）)])(?=$|[\s（(])')
_J_AFTER_TITLE = re.compile(rf'\s*[（(][^()（）]{{0,50}}条[^()（）]{{0,20}}[）)]\s*'
                            rf'(?:[（(]その\s*({NUM})[）)]|その\s*({NUM}))')
_J_CITED_ROW = re.compile(rf'^第{NUM}項(?:第{NUM}号)?(?:[^。]{{0,38}}欄中[「（]|[ァ-ン]?の[^。]{{1,24}}[はをが])')
_J_CONT = re.compile(rf'^(?:\d*第{NUM}[項号]|[のをに及、]|から|まで|若しくは|[(（]第{NUM}条)')
_J_SUP = re.compile(r'[附付]\s*則\s*(?:[(（]\s*((?:明治|大正|昭和|平成|令和|同年)[^()（）\n]{1,100})[）)])?\s*抄?')
_J_ANN = re.compile(rf'((?:[附付]\s*則\s*)?(別\s*記\s*様\s*式|別\s*[表図紙記]|附\s*[表録]|様\s*式)'
                    rf'(?:\s*第?\s*({NUM}(?:(?:\s*号)?\s*[のノ―－-]\s*{NUM})*)(?![\d{HAN}条項])(?:\s*号)?)?)')
_J_POINTER = re.compile(r'^(?:[のをにはがで、及又）)]|中[「（]|(?:[ァ-ン左右上下]|第?\d+)欄[にのを]|[とよ]り|から)')
_K_ANN = re.compile(r'(별\s*([표지])(?:\s*제?\s*(\d+(?:\s*(?:호\s*)?의\s*\d+)?)(?:\s*호)?'
                    r'(?:\s*(?:[~～-]|및)\s*(?:별\s*표\s*)?제?\s*(\d+(?:\s*의\s*\d+)?)\s*호?)?)?(?:\s*서\s*식)?)')
_Z_ANN = re.compile(rf'(附([件表錄录圖图])(?:\s*[-－]?\s*({NUM}))?)')
_K_FORM = re.compile(r'^(?:서\s*식\s*(\d+)|제\s*(\d+)\s*호\s*서\s*식)')
_K_RANGE = re.compile(r'\s*(?:[~～,]|부터|및)\s*(?:별지\s*)?제\s*\d+\s*호(?:\s*서식)?(?:\s*까지)?(?=$|\s*[]】〕］])')
_K_LIST = re.compile(r'별\s*([표지])\s*제?\s*\d+(?:\s*호?\s*,\s*(?:별\s*\1\s*)?제?\s*\d+){1,50}'
                     r'(?:\s*호)?(?:\s*서\s*식)?')
_K_MIXED = re.compile(r'(별\s*표.+?)\s*(?:,|및)\s*(별\s*지.*)')
_K_PAIR = re.compile(r'\[별지\s*제\s*\d+\s*호\s*서식\]\s*에서\s*\[별지\s*제\s*\d+\s*호\s*서식\]\s*까지')
_K_PART = re.compile(r'\s*(?:[（(]([갑을병정]|\d+(?:-\d+)?)[)）]|의\s*(\d+)|부표\s*(\d+)|(?<=호)(\d+)\s*서식)')
_K_OMIT = re.compile(r'(?:(?:내지|부터|에서|및|~|∼|～)?\s*제\s*\d+\s*[조호]\s*(?:까지|는)?\s*|'
                     r'[①-⑳]\s*(?:(?:부터|~|∼|～)\s*[①-⑳]\s*(?:까지)?\s*)?)?'
                     r'[（(〈<”]?\s*(?:생\s*략|삭\s*제|省略)(?:$|[\s<〈(.）)\]])')
_K_DELETED = re.compile(r'\[\s*(?:본\s*조\s*)?삭\s*제[\s.\d]*\]')
_K_PAIR_OMIT = re.compile(r'(\s*및\s*제\s*(\d+)\s*조)\s*(?:\([^()]{1,60}\)\s*)?\(?생\s*략\)?')
_K_MOVE = re.compile(r'^(?:[〔\[]?\s*(?:종전\s*)?제\s*\d+\s*조[^.]{0,38}로\s*이동|이동\s*[〔\[])')
_K_INSTRUCTION = re.compile(r'^(?:[（(][^()（）]{1,70}[)）]\s*)?(?:중(?:\s|[“「])|'
                            r'[을를]\s*(?:다음과|삭제|각각|제\s*\d)|'
                            r'(?:(?:각\s*호|제목)\s*외의\s*부분|본문|단서|후단)\s*(?:중|[을를]\s*(?:제|다음|삭제))|'
                            r'앞에\s*(?:[“"「]|장\s*번호)|제\s*\d+\s*항을\s*제목\s*외의|'
                            r'제\s*\d+\s*[항호].{0,65}(?:중\s|[을를]\s*(?:다음과|각각|삭제)))')
_K_BRANCH = re.compile(r'^(제\s*\d+\s*조\s*의\s+\d+)(?![\d가-힣])')
_K_PLAIN = re.compile(r'^(?!(?:중|제\s*\d|각\s*호|제목|본문|앞의|후단|다음에|같은|및|또는|에\s|의\s))'
                      r'(?:이\s*(?:조례|규칙|규정|법)|[가-힣]{2,}(?:은|는|이|가)\s|[가-힣]{2,}의\s+[가-힣]+[은는이가]\s)')
_K_SUP = re.compile(r'^부\s*칙\s*(.{1,240})')
_K_POINTER = re.compile(r'\s*(?:중\s*[「“]|(?:에(?:서)?|[의을를])(?:\s|$)|'
                        r'제\s*\d+\s*[조항]\s*(?:중\s|[의를을]|에\s))')
_K_DAY = re.compile(r'(?<!\d)(\d{1,2}|\d{4})\s*[.．·ㆍ・-]\s*(\d{1,2})\s*[.．·ㆍ・-]\s*(\d{1,2})(?!\d)')
_K_SERIAL = re.compile(r'(?:제\s*|(?:조례|규칙)\s*(?:제\s*)?)(\d+)(?!\d|\s*[조항]|\s*[.．·ㆍ・-]\s*\d)')
_J_OMIT = re.compile(rf'(?:(?:、|及び|並びに|から|乃至|～)\s*第{NUM}条(?:の{NUM})*(?:まで)?\s*)+削除')


def _num(raw):
    return '_'.join(str(number(x)) if number(x) is not None else x for x in re.findall(NUM, raw))


def _ko_group_end(t, start, limit):
    """Keep all title and serial groups, including nested parentheticals."""
    depth, end = 0, start
    for i in range(start, limit):
        ch = t[i]
        if ch in '〈<＜({（[［':
            depth += 1
        elif depth:
            if ch in '〉>＞)）]］}':
                depth -= 1
                end = i + 1
        elif ch not in ' .ㆍ·\t':
            break
    return limit if depth else end


def _ko_supplement(t, match):
    """Residual dated or titled 부칙, after the ordinary designation rules.

    Some copies drop a delimiter. Require evidence of a date or promulgation
    rather than taking a reference to 부칙 제1조 as a new block. No inferred
    century or number: a title alone has an unnumbered block address.
    """
    # The first operative words may follow the closing delimiter on
    # the same line. Do not read their dates as part of the address.
    start = match.start(1)
    end = _ko_group_end(t, start, match.end())
    if start < end < match.end():
        if _K_POINTER.match(t[end:]):
            return None
        t = t[:end]
    elif len(t) > match.end():
        return None
    tail = t[start:]
    tail = tail.lstrip(' .ㆍ·')
    if re.search(r'(?:다\.|중\s*[「“]|^제\s*\d+\s*[조항])', tail):
        return None
    if not tail:
        return Label('carried', 'suppl', '', t)
    bracket = tail[0] in '〈<＜({（[［'
    dates = _K_DAY.findall(tail)
    number = _K_SERIAL.search(tail)
    bare = re.fullmatch(r"[.,)'·\s]*\d[\d.\s·ㆍ-]+[>〉)）\]]?", tail)
    if not bracket and not (dates and (number or bare) or re.match(r'(?:조례|규칙)\s*제\s*\d+호', tail)):
        return None
    if number:
        address = str(int(number[1]))
    elif len(dates) == 1:
        y, m, d = map(int, dates[0])
        address = f'{y}-{m:02}-{d:02}'
    elif dates or (tail[-1] in '〉>＞)）]］}' and re.search(r'조례|규칙|개정|\d+\.\s*\d+', tail)):
        address = ''
    else:
        return None
    return Label('carried', 'suppl', address, t)


def _supplement(t, lab):
    norm = re.sub(r'(?<=年)[（(]\d{4}年[)）]', '', t.replace('付', '附', 1))
    # Omitted blocks may carry a note, not operative words. Some by-laws
    # print only the issuing body's name and a regulation number.
    norm = re.sub(r'(?<=[）)])\s*(?:省?略|[(（]条文省略[）)])$', '', norm)
    if lab and lab.kind == 'carried' and _J_SUP.fullmatch(norm):
        return lab._replace(kind='division')
    if special := re.fullmatch(r'附\s*則\s*[（(](?:抄|(?![^)）]*年)[一-龥]{1,16}[都道府県市町村区](?:規則|条例)第(\d+)号)[)）]', norm):
        return Label('division', 'suppl', _num(special[1] or ''), t)
    if short := re.match(r'附\s*則\s*[(（]\s*([明大昭平令])(?=[元\d]+年)', norm):
        era = dict(明='明治', 大='大正', 昭='昭和', 平='平成', 令='令和')
        norm = norm[:short.start(1)] + era[short[1]] + norm[short.end(1):]
    if len(norm) < 500 and not _J_SUP.fullmatch(norm):
        compact = ''.join(norm.split()).replace('（', '(').replace('）', ')')
        # Read the promulgation, not the numbers in the descriptive title.
        compact = re.sub(r'(?<=号)(?:、[^。()]+改正|\(題名改正\))(?=\)抄?$)', '', compact)
        if inside := re.fullmatch(r'附則\([^()。]+\(([^()]+号)\)\)抄?', compact):
            compact = f'附則({inside[1]})'
        if pair := re.fullmatch(r'附則\(([^()]+号)\)から附則\(([^()]+号)\)まで(?:省)?略', compact):
            serials = pair.groups()
        elif multiple := re.fullmatch(r'附則\(／([^()]+号)／\)抄?', compact):
            serials = multiple[1].split('／')
        else:
            serials = ()
        if serials:
            labs = [hook.designation(JA, f'附則({x})') for x in serials]
            if all(x and x.kind == 'carried' for x in labs):
                return Label('division', 'suppl', '_'.join(x.label for x in labs), t)
        norm = compact
    if not _J_SUP.fullmatch(norm):
        return None
    if lab and lab.kind == 'carried':
        return lab._replace(kind='division')
    # 抄 can appear inside the closing bracket. Read the same printed number.
    alt = hook.designation(JA, re.sub('抄(?=[）)])', '', norm))
    if alt and alt.kind == 'carried':
        return alt._replace(kind='division', raw=t)
    # A date alone, with no promulgation number, is still a new scope.
    return Label('division', 'suppl', re.sub(r'[\s()（）抄附付則]', '', norm), t)


def _annex(gid, t):
    """A table/form heading, as opposed to an inline pointer to that table."""
    if gid == KO:
        if len(t) < 150 and (mixed := _K_MIXED.fullmatch(t)):
            # A single printed heading can join table and form ranges.
            a, b = (x.strip() for x in mixed.groups())
            left, right = _annex(KO, a), _annex(KO, b)
            if left and right and left.raw == a and (right.raw == b or re.fullmatch(
                    r'\s*[(（][^()（）.]{1,50}[)）]', b[len(right.raw):])):
                key = f'{left.label}_form_{right.label}'.strip('_') if right.label else left.label
                return Label('annex', 'sch', key, t[:t.rindex(right.raw) + len(right.raw)])
            return None
        if _K_PAIR.fullmatch(t):
            return Label('annex', 'form', _num(t), t)
        if series := _K_LIST.fullmatch(t):
            return Label('annex', 'form' if series[1] == '지' else 'sch', _num(t), t)
    brackets = t.startswith(('[', '【', '［'))
    # Bracketed Japanese forms are links between provisions, not the
    # forms themselves. Korean printed form headings use the brackets.
    if brackets and gid == JA:
        return None
    body = t[1:].lstrip() if brackets else t
    pat = _J_ANN if gid == JA else _K_ANN if gid == KO else _Z_ANN
    m = pat.match(body)
    if gid == JA and (form := _J_FORM.match(body)):
        raw, name, n = form[0], '様式', form[0]
    elif m:
        raw, name, n = m.group(1, 2, 3)
        if gid == KO and m[4]:
            n += '_' + m[4]
        if gid == KO and (name == '지' or raw.endswith('식')) and (ran := _K_RANGE.match(body[len(raw):])):
            n = (n or '') + '_' + ran[0]
            raw += ran[0]
    elif gid == KO and (form := _K_FORM.match(body)):
        raw, name, n = form[0], '지', form[1] or form[2]
    else:
        return None
    raw = raw.strip()
    rest = body[len(raw):]
    if gid == JA and (extra := _J_ANN_NUM.match(rest)):
        raw += extra[0]
        rest = rest[extra.end():]
        n = (n + '_' if n else '') + extra[0]
    part_key = ''
    if gid == JA and n and '式' in name and (part := _J_PART.match(rest)):
        part_key = part[1] or part[2]
        raw += part[0]
        rest = body[len(raw):]
    elif gid == JA and n and '式' in name and (part := _J_AFTER_TITLE.match(rest)):
        # The intervening reference is printed but not part of the address.
        part_key = _num(part[1] or part[2])
        raw += part[0]
        rest = body[len(raw):]
    if gid == JA and '式' in name and rest.strip() == '削除':
        rest = ''
    if gid == KO and name == '지' and n and (part := _K_PART.match(body, len(raw))):
        # Distinguish printed parts within the same form; an arbitrary
        # parenthetical title is not itself part of the serial.
        part_key = part[1] or part[2] or (('부표' + part[3]) if part[3] else part[4])
        raw += part[0]
        rest = body[len(raw):]
    if brackets:
        # A part caption can precede the closing bracket of a Korean form.
        if gid == KO and name == '지' and (part := re.match(r'\s*[(（][^()（）\]]{1,50}[）)]', rest)):
            rest = rest[part.end():]
        title = rest.lstrip()
        if gid == KO and n and not title.startswith((']', '】', '］', '〕')):
            # A short form title is sometimes printed inside the bracket.
            inner = re.match(r'[^\[\]】］〕.]{1,60}(?=[]】］〕])', title)
            if not inner or re.search(r'같이|\s중\s|에\s*따', inner[0]):
                return None
            if not ('식' in raw or len(inner[0]) <= 3 or (name == '표' and rest[0].isspace())):
                return None
            title = title[inner.end():]
        if not title.startswith((']', '】', '］', '〕')):
            return None
        suffix = title[1:]
        if gid == KO and re.fullmatch(r'\s*(?:[가-힣]\s+){2,}[가-힣]', suffix):
            suffix = ''  # spaced caption such as 의 견 제 출 서
        if re.match(r'^\s*(?:[의을를은는와과](?:\s|$)|에(?:서|\s|$))', suffix):
            return None
    elif rest:
        if gid == JA:
            if re.search(r'欄中|を削|を第|の表中|の表の|に改め|中\s*「', rest):
                return None
            if _J_POINTER.match(rest.lstrip()):
                return None
            if not re.fullmatch(r'\s*(?:[(（［〔].{1,100}[)）］〕](?!の|に|を|は|が)[^。、]{0,60}|[　 ]+[^。\t]{1,100})', rest):
                return None
        elif gid == KO:
            if not re.match(r'^[\s.(（:－_\[\])<>-]', rest) or len(rest) > 150:
                return None
            if n and re.fullmatch(r'\s*(?:[（(].+[)）]|[-－]\s*[^.]+)', rest) and '다.' not in rest:
                rest = ''  # caption, not a sentence
            if re.search(r'(?:다\.|따라|따른|에서|\s중(?:\s|$)|\s[에의을를은는]\s|같이|각각)', rest):
                return None
        elif not re.fullmatch(r'\s*[:：]?\s*', rest):
            if gid != HANS or name != '件' or not re.fullmatch(r'(?:\s*[:：]\s*|\s+)[^。；，、]{1,100}', rest):
                return None
            if re.match(r'\s*(?:规定|所示|所列|的|之|办理)', rest):
                return None
    step = 'form' if name == '지' or '式' in name else 'sch'
    key = _num(n or '') + ('_' + part_key if part_key else '')
    return Label('annex', step, key, raw)


_COMPACT = re.compile(rf'^(第\s*{NUM}\s*[编編章节節款])([一-龥]{{2,22}})$')
_Z_PART = re.compile(rf'第(?:\s*{NUM})?')


def _wrapped(gid, A, ls, i, a):
    """Broken ordinal on up to three lines. Match the original whitespace."""
    for c, d in ls[i + 1:i + 6]:
        t = A[a:d].decode('utf-8', 'replace').strip().lstrip('#').strip()
        if _Z_PART.fullmatch(t):
            continue
        if (lab := hook.designation(gid, t)) and lab.kind in ('division', 'provision'):
            return t, d
        break


def _ja_deletion(t, lab):
    """For a deleted pair only consecutive ordinals are a continuous range."""
    tail = t[len(lab.raw):]
    if not _J_OMIT.match(''.join(tail.split())):
        return None
    if full := hook.designation(JA, t):
        if full.end:
            return full
    pair = re.match(rf'\s*(?:及び|、)\s*第\s*({NUM})\s*条(?=\s*削除)', tail)
    if pair and lab.label.isdecimal() and number(pair[1]) == int(lab.label) + 1:
        end = str(int(lab.label) + 1)
        return lab._replace(raw=lab.raw + pair[0], label=lab.label + '..' + end, end=end)
    return lab


def _designation(gid, t, lab, display, cabinet=False):
    if gid == KO and (branch := _K_BRANCH.match(t)):
        lab = Label('provision', 'art', _num(branch[1]), branch[1])
    if gid == JA and t.startswith(('附', '付')) and re.match(r'[附付]\s*則(?!\s*別)', t):
        return _supplement(t, lab)
    if t.startswith(('別', '様', '附', '付', '별', '서', '제', '[', '【', '［')) or (
            gid == JA and t.startswith('第') and '様' in t[:40]):
        ann = _annex(gid, t)
        if ann:
            return ann
    if gid in (HANS, HANT) and t in ('附则', '附則'):
        return Label('division', 'suppl', '', t)
    if gid == KO and not lab and (su := _K_SUP.match(t)):
        return _ko_supplement(t, su)
    if gid == KO and re.match(r'칙\s*[(（]\s*\d{4}\..*제\s*\d+\s*호', t):
        full = hook.designation(KO, '부' + t)
        if full and full.kind == 'carried':
            return full._replace(raw=t)
    if gid in (HANS, HANT) and not lab and t.startswith('第'):
        # Column break displaced before 條, or retained as a private
        # separator after it. Require substantive prose, not the tail of
        # an article reference. Keep the spaces in the printed number.
        field = re.match(rf'(第\s*{NUM}(?:\s+[条條](?!第|之|规定|規定|所|至|及|或|和)(?=[一-鿿])|'
                         rf'\s*[条條](?=\uf8f8\s)))', t)
        if field:
            return hook.designation(gid, field[1])
    if gid in (HANS, HANT) and (caption := re.fullmatch(
            rf'(第\s*{NUM}\s*[编編章节節])[一-龥]{{2,20}}[(（][一-龥]{{1,10}}[)）][一-龥]{{1,10}}', t)):
        if not t.endswith(('规定', '規定', '执行', '適用')):
            return hook.designation(gid, caption[1])
    if gid == JA and lab and lab.kind == 'division':
        # Flush headings include particles, loanwords and parenthetical
        # captions. Exclude contents lines with article ranges, directions
        # and prose opening with a reference to another chapter.
        title = t[len(lab.raw):]
        if (re.fullmatch(r'[一-龥ァ-ヿ][一-龥ぁ-ヿA-ZＡ-Ｚ\d、()（）]{1,90}', title)
                and not title.startswith(('第', '及び', '又は', '中第'))
                and not re.search(r'第\s*' + NUM + '[章節条款]', title)
                and not title.endswith(('参照', '関係', '以下', '以上', '準用', '適用', '改正', '規定', '所定'))):
            return lab
    if gid in (JA, HANS, HANT) and (compact := _COMPACT.fullmatch(t)):
        # A short caption set solid, not a cross-reference. Do not infer
        # an article from arbitrary text following its number.
        if not compact[2].endswith(('参照', '関係', '以下', '以上', '準用', '適用', '改正',
                                    '规定执行', '规定', '規定', '所列', '所定', '所称')):
            return hook.designation(gid, compact[1])
        return None
    if not lab:
        return None
    if lab.kind == 'carried' and gid == KO:
        if _K_POINTER.match(t[len(lab.raw):]):
            return None
        return lab
    if lab.kind not in ('division', 'provision'):
        return None
    if not t.startswith(('第', '제')):
        return lab if display else None  # bilingual headings
    rest = t[len(lab.raw):]
    if lab.kind == 'division':
        if gid == KO:
            if re.fullmatch(r'\s*<(?:장 번호 및 제목 )?삭\s*제[\d\s.]*>(?:\s*\d{2,4}\.\s*\d{1,2}\.\s*\d{1,2}\.?)?', rest):
                return lab
            if re.fullmatch(r'[·ㆍ]\s*[가-힣][가-힣·ㆍ\s]{1,80}', rest):
                return lab
        # A chapter caption can enumerate several benefits, with no terminal full stop.
        limit = 240 if gid == JA else 100
        if rest and (len(rest) > limit or rest.endswith(('。', '.')) or not rest[0].isspace()):
            return None
    elif gid == KO:
        body = rest.lstrip()
        if _K_DELETED.fullmatch(body):
            return lab
        if (pair := _K_PAIR_OMIT.fullmatch(rest)) and lab.label.isdecimal():
            if int(pair[2]) == int(lab.label) + 1:
                return lab._replace(raw=lab.raw + pair[1], label=lab.label + '..' + pair[2], end=pair[2])
        if _K_INSTRUCTION.match(body):
            return None
        if body.startswith(lab.raw):
            body = body[len(lab.raw):].lstrip()
        plain = cabinet and not re.match(r'(?:및|부터|또는|제\s*\d|에\s)', body)
        if not (display or not body or body.startswith(('(', '（')) or _K_OMIT.match(body)
                or (rest[0].isspace() and (plain or _K_MOVE.match(body) or _K_PLAIN.match(body)))):
            return None
    elif gid == JA:
        if rest and '削除' in rest and (deleted := _ja_deletion(t, lab)):
            return deleted
        if not display and any(ch.isspace() for ch in lab.raw) and _J_CONT.match(''.join(rest.split())):
            return None
        if _J_COMMAND.match(rest.lstrip()) or rest.lstrip().startswith(('の規定', 'に規定', 'に掲げ')):
            return None
        if rest and not rest[0].isspace() and not _J_OMIT.match(rest):
            return None
        if '\t' in rest and rest.count('\t') > 1:
            return None
    elif rest and not rest[0].isspace() and not rest.startswith(('（', '(', '：', ':')):
        return None
    return lab


_POINT = re.compile(rf'^([{HAN}]+)\s*(?:、|[.．](?!\d))')
_SUB = re.compile(rf'^[（(]\s*({NUM})\s*[)）]')
_DIG = re.compile(r'^(\d{1,3})(?:、|[.．](?!\d))')


def _following(A, ls, i):
    for j in range(i + 1, len(ls)):
        c, d = ls[j]
        t = A[c:d].decode('utf-8', 'replace').strip()
        if t:
            return t
    return ''


def _attachment_pointer(t, A, ls, i):
    """Attachment inventories may be followed by a signature and date before
    the actual attachment, and often end with the name of the attachment."""
    nxt = _following(A, ls, i)
    if nxt.startswith(('所示', '所列', '的', '之', '规定', '規定', '办理', '辦理')):
        return True
    if not re.match(r'附件\s*[:：]\s*\S', t):
        return False
    for a, b in ls[i + 1:i + 15]:
        line = A[a:b].decode('utf-8', 'replace').strip()
        if not line or line == '```' or re.match(r'^\d+[.．、]', line):
            continue
        if line.startswith('附件'):
            return True
        if not re.search(r'政府|办公室|委员会|局$|\d{4}\s*年', line):
            break
    return False


_COLUMN = re.compile(rf'^([{HAN}]+)\s{{2,}}(?=\S)')
_INDENTED = re.compile(r'^\s+(\d{1,2})\xa0+(?=\D)')
_EFFECTIVE = re.compile(r'^本[一-鿿]{1,12}(?:自|從|从)(?:\d{4}年|[印公發发頒颁][布發发佈]).{0,24}'
                        r'(?:施行|[實实]施|[執执]行|生效)')


def _notice(A):
    """Unpunctuated columnar notices without an article or item stream."""
    fields, numbered = [], []
    for pos, line in _parts(A, 0, len(A)):
        key = ''.join(line.split())
        if key in ('說明：', '辦法：'):
            fields.append((pos, pos + len(line.encode()), key))
        if m := _COLUMN.match(line):
            numbered.append((pos, pos + len(line.encode()),
                             Label('paragraph', 'item', _num(m[1]), m[1])))
    if [x[2] for x in fields] == ['說明：', '辦法：']:
        out = []
        for i, (a, b, _) in enumerate(fields):
            out.append((a, b, Label('heading', 'notice_heading', '', '')))
            end = fields[i + 1][0] if not i else len(A)
            body = next(_parts(A, b, end), None)
            if body:
                out.append((body[0], end, Label('paragraph', 'notice_body', '', '')))
        return out
    if [x[2].raw for x in numbered[:2]] == ['一', '二']:
        return numbered
    return []


_DAY = re.compile(r'\d{4}\s*年\s*\d{1,2}\s*月\s*\d{1,2}\s*日')
_OFFICE = re.compile(r'[一-鿿]{1,32}(?:政府|[办辦]公室|局|领导小组|常委[会會]|委[员員][会會])')
_NEXT_TITLE = re.compile(r'[^。，、；：\t]{2,85}(?:方案|[办辦]法|[计計][划畫]|目[录錄])')


def _publication(tail):
    """Only publication furniture between the dated block and the next mark."""
    copy = False
    for t in tail:
        if t.startswith(('抄送：', '抄送:')):
            copy = True
        elif copy and re.fullmatch(r'[一-鿿，、]{1,80}。', t):
            continue
        elif not (t in ('```', '```text') or t.startswith(('公开方式：', '（此件', '(此件'))
                  or re.fullmatch(r'[—-]\s*\d{1,3}\s*[—-]|━{3,}|英文版：.+\.pdf', t)
                  or re.fullmatch(r'[一-鿿]{2,36}\s*' + _DAY.pattern + r'\s*印[发發]', t)):
            return False
    return True


def _zh_contents(A, marks, *, hans=False):
    """A chapter title can recur without its number above the first article.
    Match its actual printed line, never promote the contents entry itself.
    """
    if not marks or '目'.encode() not in A or not ('录'.encode() in A or '錄'.encode() in A):
        return marks
    lines = [(p, t.strip()) for p, t in _parts(A, 0, len(A))]
    i = next((i + 1 for i, (_, t) in enumerate(lines) if re.fullmatch(r'目\s*[录錄]', t)), None)
    if i is None:
        return marks
    titles = []
    while i < len(lines) and (m := re.fullmatch(rf'第\s*{NUM}\s*章\s+(.{{2,42}})', lines[i][1])):
        titles.append(m[1].strip())
        i += 1
    plain = hans and not titles
    if plain:
        while i < len(lines):
            t = ''.join(lines[i][1].split())
            if not re.fullmatch('[一-鿿]{2,12}', t) or t in titles:
                break
            titles.append(t)
            i += 1
        if not titles or titles[0] != '总则':
            return marks
        if titles[-1] == '附件':
            titles.append('附则')
    if len(titles) < 2:
        return marks
    starts = {p: lab.kind for p, _, lab in marks}
    cuts = {}
    j = 0
    for (p, t), (q, _) in zip(lines[i:], lines[i+1:]):
        if plain:
            t = ''.join(t.split())
        if p in starts or starts.get(q) != 'provision' or t not in titles[j:]:
            continue
        j = titles.index(t, j) + 1
        cuts[q] = p
    out = []
    for a, b, lab in marks:
        if a in cuts:
            x = cuts[a]
            if out and out[-1][1] > x:
                u, _, prev = out[-1]
                if prev.step != 'notice_body':
                    out.append((a, b, lab))
                    continue
                out[-1] = (u, x, prev)
            out.append((x, a, Label('heading', 'contents_title', '', '')))
        out.append((a, b, lab))
    return out


_INLINE_DAY = re.compile(_OFFICE.pattern + r'\s+' + _DAY.pattern)
_SIGNER = re.compile(r'(?:(?:[一-鿿]{0,8}[市省]\s*长)\s*[一-鿿]{0,5}|[一-鿿]{2,32}(?:主席团|检察院))')
_ENACTED = re.compile(r'.*(?:方案|办法|细则|条例|意见|规定|政策|措施|决定|守则|规则|标准|计划|制度|公告|港章|目录|通知|通告)'
                      r'(?:[（(][^()（）]{1,24}[)）])?》?')


def _issuer(text):
    return (_SIGNER.fullmatch(text) or _OFFICE.fullmatch(text) or
            all(_OFFICE.fullmatch(s) or _SIGNER.fullmatch(s) for s in text.split()))


def _front_matter(lines, end):
    """Group wrapped title lines, but not the first directive or preamble."""
    block = [(p, t) for p, t in lines if p < end and not _publication([t])]
    title = ''
    for k, (_, text) in enumerate(block[:4]):
        if re.search('[。；：]', text) or text.startswith('##'):
            break
        title += ''.join(text.split())
        if len(title) > 100:
            break
        if _ENACTED.fullmatch(title):
            h = block[0][0]
            for body, following in block[k+1:]:
                if (following.startswith(('（', '(', '第')) or re.match(r'\d{4}\s*年', following) or
                        (len(following) < 60 and not re.search('[。；：]', following)
                         and _ENACTED.fullmatch(''.join(following.split())))):
                    continue
                return h, body
            return h, end
    return None


def _printed_list(lines, display=False):
    out = []
    for p, t in lines:
        m = re.match(r'(附件\s*[:：]\s*)?(##\s*)?([1-9]\d?)[.．](?!\d)', t)
        if m and (not display or m[2]):
            if int(m[3]) != len(out)+1:
                return []
            out.append((p, p+len(t.encode()), Label('paragraph', 'item', m[3], m[3])))
    return out if len(out) >= 2 else []


def _inventory(A, start, end):
    items = _printed_list([(p, t.strip()) for p, t in _parts(A, start, end)])
    if not items or items[0][0] > start:
        items.insert(0, (start, items[0][0] if items else end, Label('paragraph', 'notice_body', '', '')))
    return items


def _notice_prose(A, start, stop, *, body=False):
    """Separate a notice after its address, not at the printer's line wraps."""
    lines = list(_parts(A, start, stop))
    cuts = [start] if body else []
    for k, (p, t) in enumerate(lines):
        if not k:
            continue
        prev = lines[k-1][1].strip()
        if (not cuts and prev.endswith(('：', ':')) and len(prev) < 180
                and not prev.startswith(('http', '附件', '---'))
                and (t.strip().endswith(('。', '！', '：', '，')) or t.lstrip().startswith('《'))):
            cuts.append(p)
        elif prev.endswith(('。', '！')) and (t[:1].isspace() or (cuts and t.rstrip().endswith('。'))):
            cuts.append(p)
        elif not cuts and prev.endswith(('：', ':')) and t[:1].isspace():
            cuts.append(p)
        elif not cuts and (t.lstrip().startswith('《') or
                           (t.rstrip().endswith('。') and (t.lstrip().startswith(('现将', '根据', '会议', '为'))
                                                         or re.match(r'\d{4}年', t.lstrip())))):
            cuts.append(p)
    return [(p, q, Label('paragraph', 'notice_body', '', '')) for p, q in zip(cuts, cuts[1:] + [stop])]


def _zh_dates(A, marks, *, hans=False):
    """An issuer and date end the notice, not the attached enactment.
    Also recover a title and its preface if they precede the next sequence.
    """
    if not re.search(rb'\d{4}\s*' + '年'.encode(), A):
        return marks
    lines = [(p, t.strip()) for p, t in _parts(A, 0, len(A))]
    if not marks and any(_DAY.fullmatch(t) for _, t in lines):
        marks = _printed_list(lines, display=True)
    extra, moved = [], set()
    floor = 0
    for i, (pos, line) in enumerate(lines):
        inline = _INLINE_DAY.fullmatch(line)
        if not i or not (inline or _DAY.fullmatch(line)):
            continue
        j = i
        while j and _issuer(lines[j - 1][1]):
            j -= 1
        a = lines[j][0]
        before = next((m for m in reversed(marks) if m[0] < a), None)
        nxt = next((m for m in marks if m[0] >= a), None)
        end = nxt[0] if nxt else len(A)
        if end <= pos or (before and before[1] > a) or a < floor:
            continue
        after = lines[i + 1] if i + 1 < len(lines) and lines[i + 1][0] < end else None
        title = after and _NEXT_TITLE.fullmatch(after[1])
        front = _front_matter(lines[i+1:], end) if not before and nxt else None
        if j == i and not inline and not (
                (title and before and before[2].step == 'item' and after[1].endswith('方案')) or
                (front and lines[i-1][1].endswith('。'))):
            continue
        if j and re.fullmatch(r'特此(?:通知|通告|公告)。?', lines[j - 1][1]):
            a = lines[j - 1][0]
        if before and before[2].kind == 'annex':
            x, y, lab = before
            listing = A[x:a].decode('utf-8', 'replace').strip()
            if title and re.fullmatch(r'附件\s*[:：]\s*' + re.escape(after[1]), listing):
                moved.add(x)
                if hans:
                    extra.extend(_inventory(A, x, a))
                    extra.append((after[0], after[0] + len(after[1].encode()), lab))
                    extra.extend(_printed_list([(p, t) for p, t in lines[i+2:] if p < end]))
                else:
                    extra.append((after[0], end, Label('annex', 'sch', '', '')))
            elif title and nxt and nxt[2].kind in ('division', 'provision'):
                # The attachment is itself a notice issuing a titled text.
                extra.extend(_notice_prose(A, y, a))
                extra.append((after[0], end, Label('heading', 'notice_heading', '', '')))
            elif (re.match(r'附件\s*[:：]', listing) and (not nxt or nxt[2].kind == 'annex')
                  and _publication([t for p, t in lines[i+1:] if p < end])):
                # Attachment inventory before the signature, not the annex.
                moved.add(x)
                extra.extend(_inventory(A, x, a))
            else:
                continue
            if x in moved and before == marks[0]:
                extra.extend(_notice_prose(A, floor, x))
        elif front or (title and (nxt or before)):
            if not before:
                extra.extend(_notice_prose(A, floor, a))
            if front:
                h, body = front
            else:
                h = after[0]
                body = min(end, lines[i + 2][0]) if i + 2 < len(lines) else end
            toc = next((p for p, t in lines[i+1:] if h < p < body and re.fullmatch(r'目\s*[录錄]', t)), body)
            extra.append((h, toc, Label('heading', 'notice_heading', '', '')))
            if toc != body:
                extra.append((toc, body, Label('heading', 'contents_title', '', '')))
            if body < end:
                extra.extend(_notice_prose(A, body, end, body=True))
        elif (after and not before and nxt and nxt[2].step == 'item' and
              after[1].startswith('为') and after[1].endswith('：')):
            extra.extend(_notice_prose(A, floor, a))
            extra.extend(_notice_prose(A, after[0], end, body=True))
        elif after and not _publication([t for p, t in lines[i + 1:] if p < end]):
            continue
        extra.append((a, pos + len(line.encode()), Label('signature', 'closing', '', '')))
        floor = end
    return sorted([m for m in marks if m[0] not in moved] + extra, key=lambda m: m[0])


_PRINTED = re.compile(r'([一-鿿]{0,36})\d{4}年\d{1,2}月\d{0,2}日印发')
_COPY = re.compile(r'(?:[抄分]送|公开方式)[:：]')


def _imprints(A, marks):
    """An imprint is publication matter, even after a table. Sometimes
    another complete notice follows, with its own serial, title and address.
    """
    if not any(t.encode() in A for t in ('印发', '抄送', '分送')):
        return marks
    lines = [(p, ''.join(t.split()).strip('|')) for p, t in _parts(A, 0, len(A))]
    signed = {a for a, _, l in marks if l.kind == 'signature'}
    for i, (p, t) in enumerate(lines):
        match = _PRINTED.fullmatch(t)
        if not match and not (p in signed and _DAY.search(t)):
            continue
        j = i
        if match and not match[1]:
            if not i or not _OFFICE.fullmatch(lines[i-1][1]):
                continue
            j -= 1
        if j and re.fullmatch(_OFFICE.pattern + _DAY.pattern, lines[j-1][1]):
            j -= 1
        for k in range(j-1, max(-1, j-9), -1):
            u = lines[k][1]
            if _COPY.match(u) or re.fullmatch(r'(?:━{3,}|---|[—-]\d{1,3}[—-])', u):
                j = k
            elif re.search(r'[:：；]|^第|^##|\d', u):
                break
        a = lines[j][0]
        if not a or not match and a == p:
            continue
        before = next((m for m in reversed(marks) if m[0] < a), None)
        if any(a <= x <= p and l.kind != 'signature' for x, _, l in marks):
            continue
        if before and (before[1] > a or before[2].kind == 'signature'):
            continue
        end = next((x for x, _, _ in marks if x > p), len(A))
        tail = [(x, s) for x, s in lines[i+1:i+15] if x < end]
        more = []
        if i+15 < len(lines) and lines[i+15][0] < end and not any('号' in s for _, s in tail[:4]):
            continue
        if tail and any(re.fullmatch(r'.{1,16}〔\d{4}〕\d+号', s) for _, s in tail[:4]):
            h = tail[0][0]
            body = next((x for x, s in tail if s.endswith(('议案', '决议', '通知'))), None)
            if body is None:
                continue
            q = next((x for x, s in tail if x > body and not s.startswith(('(', '（'))), end)
            more.append((h, q, Label('heading', 'notice_heading', '', '')))
            more.extend(_notice_prose(A, q, end, body=True))
        elif not all(_publication([s]) or re.fullmatch(r'英文版：|.{1,500}\.(?:pdf|docx?)|[—-]\d{1,3}[—-]', s)
                     for _, s in tail):
            continue
        if not before:
            addr = next((x for x, s in lines[:i] if s.endswith(('常委会:', '常委会：'))), None)
            more.extend(_notice_prose(A, addr or 0, a, body=addr is not None))
        marks = [m for m in marks if not a <= m[0] <= p]
        marks += [(a, p + len(t.encode()), Label('signature', 'closing', '', ''))] + more
        marks.sort(key=lambda m: m[0])
    return marks


# A second copy of the title on both sides of a date corroborates the
# boundary even when all line breaks between the two instruments are gone.
_JOINED = re.compile(r'(?<=。)(附件[:：]([^。\n：:]{4,90}?))(\d{4}年\d{1,2}月\d{1,2}日)'
                     r'(附件[:：]\2)(第一章)\s*总\s*则\s*$')
_PART_TITLE = re.compile(rf'(第([{HAN}]+)部分)\s+[一-鿿]{{2,18}}')


def _attachment_points(A, a, end):
    # The same lead is also used for rows of tables. Require a run from
    # one and reject column separators, fences and display/body pairs.
    block = A[a:end]
    if '一、'.encode() not in block or re.search(rb'[\t|]|```', block):
        return []
    pts, intro = [], []
    for p, t in _parts(A, a, end):
        if not pts and t.rstrip().endswith('如下修改：'):
            intro = [(p, p + len(t.encode()), Label('paragraph', 'notice_body', '', ''))]
        if m := _POINT.match(t.lstrip()):
            n = _num(m[1])
            if n != str(len(pts) + 1):
                return []
            pts.append((p, p + len(t.encode()), Label('paragraph', 'item', n, m[1])))
    return intro + pts if len(pts) >= 2 else []


def _notice_sections(A, marks):
    """Bound unnumbered prose and lists by their surrounding designations."""
    out = []
    annex = '附件'.encode()
    for i, (a, b, lab) in enumerate(marks):
        nxt = marks[i + 1] if i + 1 < len(marks) else None
        end = nxt[0] if nxt else len(A)
        if lab.step == 'notice_part':
            out.append((a, b, lab))
            lines = [(p, t.strip()) for p, t in _parts(A, b, end)]
            if lines:
                items = _printed_list(lines)
                if not items or items[0][0] > lines[0][0]:
                    out.extend(_notice_prose(A, lines[0][0], items[0][0] if items else end, body=True))
                out.extend(items)
            continue
        if lab.kind == 'annex' and lab.raw.startswith('附件'):
            if re.match(r'附件\s*[:：]', A[a:b].decode().strip()):
                lines = [(p, t.strip()) for p, t in _parts(A, a, end)]
                if (re.match(r'附件\s*[:：](?:\s*1[.．]|\s*$)', lines[0][1]) and
                        any(t.startswith('## ') for _, t in lines) and _printed_list(lines)):
                    out.extend(_inventory(A, a, end))
                    continue
            out.append((a, b, lab))
            out.extend(_attachment_points(A, a, end))
            continue
        if lab.step == 'item' and nxt:
            if nxt[2].kind == 'provision' and annex in A[b:end]:
                text = A[b:end].decode()
                if m := _JOINED.search(text):
                    p, q, r, s = [b + len(text[:m.start(k)].encode()) for k in (1, 3, 4, 5)]
                    out.extend([(a, b, lab), (p, q, Label('paragraph', 'notice_body', '', '')),
                                (q, r, Label('signature', 'closing', '', '')),
                                (r, s, Label('annex', 'sch', '', '附件')),
                                (s, end, Label('division', 'chp', '1', '第一章'))])
                    continue
            if nxt[2].step == 'chp' and nxt[2].label == '1':
                tail = list(_parts(A, b, end))[-2:]
                if (len(tail) == 2 and re.fullmatch('[一-鿿]{4,36}', tail[0][1].strip())
                        and re.fullmatch('[一-鿿]{0,12}制度', tail[1][1].strip())):
                    out.extend([(a, b, lab), (tail[0][0], end, Label('heading', 'notice_heading', '', ''))])
                    continue
        out.append((a, b, lab))
    return out


def _pointers(A, marks):
    # An inventory preceding a signature or the actual annex belongs to
    # the notice. It may fall inside an earlier preamble cut.
    out, start = [], 0
    for a, b, lab in marks:
        if lab.kind in ('signature', 'annex') and '附件'.encode() in A[start:a]:
            lines = [(p, t.strip()) for p, t in _parts(A, start, a)]
            for j, (p, t) in enumerate(lines):
                if not re.match(r'附件\s*[:：]\s*\S', t) or (out and p == start):
                    continue
                if not _printed_list(lines[j:]) and not (j == len(lines)-1 and lab.kind == 'annex'):
                    continue
                if out and out[-1][1] > p:
                    x, _, prev = out[-1]
                    if prev.step != 'notice_body':
                        break
                    out[-1] = (x, p, prev)
                if not out:
                    out.extend(_notice_prose(A, start, p))
                out.extend(_inventory(A, p, a))
                break
        out.append((a, b, lab))
        start = a
    return out


def _zh_points(out, points, A, *, hans=False):
    # Numbered directives in a notice remain peers even if an attached
    # instrument is divided into articles. In an article stream these
    # markers are read at the next level instead (article_levels).
    ordered = sorted(out + points, key=lambda m: m[0])
    mixed, group = [], []
    for m in ordered:
        if m[2].kind == 'annex':
            mixed.append(group)
            group = []
        group.append(m)
    mixed.append(group)
    result = []
    for group in mixed:
        articles = any(m[2].kind == 'provision' for m in group)
        first = next((p for p, _, l in group if l.kind in ('provision', 'division')), 0)
        prefix = [l.label for p, _, l in group if l.step == 'item' and p < first]
        before = hans and len(prefix) >= 2 and prefix == [str(k + 1) for k in range(len(prefix))]
        for a, b, lab in group:
            if articles and lab.step == 'item' and not (before and a < first):
                continue
            if (lab.step == 'suppl' and result and result[-1][2].step == 'item'
                    and not A[result[-1][1]:a].strip()):
                # A separate 附则 is the caption of this point, not a
                # division cutting an empty item out of its own title.
                x, y, item = result[-1]
                result[-1] = (x, b, item._replace(step='item_title'))
                continue
            result.append((a, b, lab))
    # A whole-notice commencement following a completed final point is
    # a peer. Never detach the text of an otherwise empty designation.
    cuts = []
    for i, (a, b, lab) in enumerate(result):
        nxt = result[i + 1] if i + 1 < len(result) else None
        if lab.step != 'item' or (nxt and nxt[2].step == 'item'):
            continue
        prev = ''
        for pos, line in _parts(A, a, nxt[0] if nxt else len(A)):
            if prev.endswith(('。', '）', ')')) and _EFFECTIVE.match(line.strip()):
                cuts.append((pos, pos + len(line.encode()), Label('paragraph', 'commencement', '', '')))
            prev = line.rstrip()
    return sorted(result + cuts, key=lambda x: x[0])


_K_OBJECT = re.compile(r'(?:부\s*칙\s*)?제\s*\d+\s*[조장절편](?:\s*의\s*\d+)?|별\s*[표지]')
_K_CHANGE = re.compile(r'(?:중\s*[“"‘「]|[을를]\s*(?:각각\s*)?(?:다음과|삭제|별[지표]와|제\s*\d)|'
                       r'(?:[을를]|부터|까지|각각)\s*(?:각각\s*)?삭제|(?:[호목항란]|제목)\s*[“"「])')
_K_REFERENCE = re.compile(r'에\s*(?:따|의|해당|규정)|의\s*규정에|(?:[조항호장표지]|\d)\s*에서\s*정')


_K_REPLACE = re.compile(r'[”"]\s*[을를]\s*\S.{0,120}(?:으?로\s*(?:한|하)|으?로,)')
_K_NUMBER_REF = re.compile(r'[을를]\s*제\s*\d+\s*[조항호](?:의\s*\d+)?\s*에')


def _ko_operation(t):
    """Instruction naming its target rather than a designation of this act."""
    m = _K_OBJECT.match(t)
    if not m:
        return False
    body = t[m.end():m.end() + 260].lstrip()
    if not body or _K_OMIT.match(body) or _K_NUMBER_REF.match(body):
        return False
    if _K_INSTRUCTION.match(body):
        return True
    # Form and chapter changes often omit 중 and simply quote the
    # substitution or name the replacement form. Require the operative verb.
    if '삭제' in body and re.search(r'[은는을를]\s*(?:이 규칙시행과 동시에\s*)?삭제한다', body):
        if not _K_REFERENCE.search(body) and not re.search(r'^\(|[.]\s', body):
            return True
    if t.startswith('별') and re.search(r'[을를]\s*별지\s*\d+\s*와 같이 한다', body):
        return True
    if (match := re.search('[“"]', body)) and _K_REPLACE.search(body, match.end()):
        head = body[:match.start()]
        if not _K_REFERENCE.search(head) and not re.search(r'[.(「]', head):
            if not head or t.startswith('별') or head.rstrip().endswith(('의', '앞의')):
                return True
    op = _K_CHANGE.search(body)
    if not op or _K_REFERENCE.search(body[:op.start()]) or _K_NUMBER_REF.match(body, op.start()):
        return False
    # Do not read through an article caption or the end of a sentence
    # to an unrelated change. A renumbering can print the former number.
    prefix = body[:op.start()]
    return not re.search(r'[.。]|[（(](?!종전)|[“「]', prefix)


def amending_text(A, a, end, parent, child):
    br = A.find(b'\n', a, end)
    if br >= 0 and A[a:br].lstrip().startswith(b'#'):
        second = next(_parts(A, br + 1, end), (end, ''))[0]
        if second == end:
            raise ValueError('missing operation after displayed target')
        child('heading', parent, a, second, label_source='counted', ext={'reading': 'amending_target'})
        a = second
    child('paragraph', parent, a, end, label_source='counted', ext={'reading': 'amending_text'})


def marks(gid, A, ls, unit=None):
    """Recognise designations, eliding only consecutive display/body twins."""
    out, points = [], []
    display_item = None
    toc, previous, in_table = None, None, False
    # This stream prints continuous numbered articles without caption delimiters.
    cabinet = gid == KO and (unit or "").startswith("2:kp-")
    leading_commands = True
    standalone = False
    consumed = 0
    before = ""
    attachment = ""
    for i, (a, b) in enumerate(ls):
        if a < consumed:
            continue
        line = A[a:b].decode('utf-8', 'replace').strip()
        display = line.startswith('#')
        t = line.lstrip('#').strip() if display else line
        if not t:
            continue
        if gid == JA:
            prev_line, before = before, t
            if t in ('条例条項', '規則条項') and prev_line == '名称':
                in_table = True
        if gid == KO:
            if leading_commands and '다' in t and '일부를다음과같이개정한다' in ''.join(
                    A[max(0, a - 360):b].decode('utf-8', 'ignore').split()):
                standalone = True
            if not display and not in_table and _ko_operation(t):
                # A parenthesised former number in a command is not the
                # caption of a fresh article, including after a displayed target.
                if (out and out[-1][2].step == 'instruction' and not A[out[-1][1]:a].strip()
                        and A[out[-1][0]:out[-1][1]].lstrip().startswith(b'#')):
                    continue
                if standalone:
                    out.append((a, b, Label('paragraph', 'instruction', '', '')))
                    continue
                if '(종전' in t:
                    continue
            if t.startswith('_별'):
                t = t[1:]
            if t.startswith(('<', '〈')):
                # Form captions also use angle brackets. Only the enclosing
                # pair changes for recognition, not the printed designation.
                t = re.sub(r'^[<〈](\s*별\s*[지표][^>〉\n]{0,72})[>〉]', r'[\1]', t)
        if gid in (HANT, HANS):
            if _Z_PART.fullmatch(t) and (cut := _wrapped(gid, A, ls, i, a)):
                line, consumed = cut
                t, b = line, consumed
            if t[0] == '目' and ''.join(t.split()) in ('目录', '目錄'):
                toc = set()
            if in_table and gid == HANT and t.startswith('└'):
                in_table = False
            if toc is None and (not in_table or (display and attachment == '附件')) and (m := _POINT.match(t)):
                if display or display_item != m[1]:
                    points.append((a, b, Label('paragraph', 'item', _num(m[1]), m[1])))
                display_item = m[1] if display else None
            else:
                display_item = None
        if not display and not t.startswith(('第', '제', '부', '칙', '付', '附', '別', '様', '별', '서', '[', '【', '［')):
            previous = None
            continue
        if gid == JA:
            if display and (twin := _J_TWIN.match(t)):
                t = line = twin[1]
            if re.fullmatch(r'[附付]\s*則', t):
                # A promulgation date on its own line is part of the heading.
                for c, d in ls[i + 1:i + 4]:
                    date = A[c:d].decode('utf-8', 'replace').strip()
                    if not date:
                        continue
                    if _J_DATE.match(date):
                        joined = A[a:d].decode('utf-8', 'replace').strip().lstrip('#').strip()
                        if _J_SUP.fullmatch(joined):
                            b = consumed = d
                            line = t = joined
                    break
        if gid == KO and re.fullmatch(r'부\s*칙\s*[〈<(\[]\d{4}\.(?:\d+\.)?', t):
            for c, d in ls[i + 1:i + 5]:
                tail = A[c:d].decode().strip()
                if not tail or tail == t:
                    continue
                if re.fullmatch(r'\d[^\n]{1,64}[>〉)\]]', tail):
                    b = consumed = d
                    line = t = A[a:d].decode().strip().lstrip('#').strip()
                break
        if gid == JA and re.match(r'[附付]\s*則\s*[(（]', t) and ('）から' in t or ')から' in t
                                                            or not re.search('[）)]', t)):
            # An omitted range and a wrapped descriptive title each form
            # one printed heading. Require a complete serial on continuation.
            for c, d in ls[i + 1:i + 4]:
                joined = A[a:d].decode().strip().lstrip('#').strip()
                if len(joined) > 480 or '。' in joined:
                    break
                if _supplement(joined, None):
                    b = consumed = d
                    line = t = joined
                    break
        lab = _designation(gid, t, hook.designation(gid, line), display, cabinet)
        if gid == HANS and toc is None and (part := _PART_TITLE.fullmatch(t)):
            lab = Label('heading', 'notice_part', _num(part[2]), part[1])
        if (gid == HANS and display and (dash := re.fullmatch(r'第((?:[二三四五六七八九]?十)?)—条', t))
                and _following(A, ls, i).startswith(t)):
            # One horizontal stroke, repeated as a dash in display and body.
            # Require both neighbours (only the successor for article one).
            base = _num(dash[1]) if dash[1] else '0'
            prev = next((m for _, _, m in reversed(out) if m.kind == 'provision'), None)
            if ((prev.label if prev else '0') == base and
                    re.match(r'\s*' + t + r'[^#]{1,1800}\s*##\s*第' + dash[1] + '二条',
                             A[b:b+5400].decode(errors='ignore'))):
                lab = Label('provision', 'art', str(int(base)+1), t)
        if lab is None:
            previous = None
            continue
        if gid in (HANS, HANT):
            if lab.kind == 'annex':
                if (toc is not None and re.search(r'\s+\d+$', t)) or _attachment_pointer(t, A, ls, i):
                    continue
                attachment = lab.raw[:2]
            if in_table and lab.kind == 'provision' and not display:
                # Bare quoted article text in the authority column or
                # extracts after 附录 are not articles of this instrument.
                continue
        if gid == KO and display and lab.kind == 'provision':
            plain = _following(A, ls, i)
            if in_table and plain == t == lab.raw:
                # The authority column prints the bare reference twice.
                continue
            tail = plain[len(lab.raw):].strip() if plain.startswith(lab.raw) else ''
            if plain.startswith(lab.raw) and (pair := _K_PAIR_OMIT.fullmatch(plain[len(lab.raw):])):
                if lab.label.isdecimal() and int(pair[2]) == int(lab.label) + 1:
                    lab = lab._replace(raw=lab.raw + pair[1], label=lab.label + '..' + pair[2], end=pair[2])
            elif (not _K_OMIT.match(tail) and re.match(r'(?:및|또는)\s*제\s*\d+\s*조', tail)
                  and not _ko_operation(plain)):
                continue  # joined references, not a range of deleted articles
            if tail and _ko_operation(plain):
                # In an amending instrument the Markdown editor can repeat each
                # target as a display. Keep operative text, without attributing
                # the target's number to this instrument. In a numbered block
                # the command stays in its existing article or paragraph.
                caption = t[len(lab.raw):].lstrip().startswith(('(', '（'))
                if leading_commands or standalone:
                    out.append((a, b, Label('paragraph', 'instruction', '', '')))
                    continue
                # A consolidated sequence may have an editorial formula
                # between the article's printed caption and its actual body.
                prev = out[-1][2]
                if not (caption and prev.kind == 'provision' and prev.label.isdecimal()
                        and str(int(prev.label) + 1) == lab.label):
                    continue
        if gid == JA:
            if lab.kind == 'annex':
                following = _following(A, ls, i)
                if _J_POINTER.match(following) or _J_CITED_ROW.match(following):
                    continue
            if lab.kind in ('provision', 'division') and lab.raw == t:
                following = _following(A, ls, i)
                if lab.kind == 'provision' and _J_COMMAND.match(following):
                    continue
                if (prev_line in ('、', '及び', '又は', '若しくは', '並びに')
                        and _J_CONT.match(following)):
                    continue
            if lab.kind == 'provision' and not display:
                # Parallel before/after columns, not restarts in the act.
                if re.search(r'\s{3,}' + re.escape(lab.raw) + r'\s', t[len(lab.raw):]):
                    continue
            if display and lab.kind == 'provision':
                # A display may repeat the target of an amending command.
                plain = _following(A, ls, i)
                if plain.startswith(lab.raw):
                    tail = plain[len(lab.raw):].lstrip()
                    if _J_COMMAND.match(tail):
                        continue
                    # A typeset continuation can be promoted to a display
                    # even though the repeated words refer to a paragraph.
                    # For a deleted range the body gives the full ordinal.
                    if '削除' in tail and (deleted := _ja_deletion(plain, lab)):
                        lab = deleted
                    elif any(ch.isspace() for ch in lab.raw) and _J_CONT.match(''.join(tail.split())):
                        continue
        if gid in (HANS, HANT) and lab.kind == 'annex' and out and out[-1][2] == lab:
            if not A[out[-1][1]:a].strip():
                continue  # attachment title repeated on the next line
        key = (lab.step, lab.label)
        if toc is not None:
            if lab.kind == 'division' and key not in toc:
                toc.add(key)
                continue
            toc = None
        if not display and previous == key:
            previous = None
            continue
        previous = key if display else None
        if lab.kind in ('annex', 'carried') or lab.step == 'suppl':
            in_table = lab.kind == 'annex'
        if in_table and gid == JA:
            if lab.kind == 'division':
                in_table = False
            elif lab.kind == 'provision':
                # Forms indexes also print bare article references as Markdown
                # headings. A provision resumes with a caption or sentence.
                inline = t[len(lab.raw):].strip()
                body = inline or _following(A, ls, i)
                caption = re.fullmatch(r'[（(][^()（）]{1,80}[)）]', prev_line)
                if display and not inline and not caption and body != '削除':
                    # A full stop in a table cell is not enough. Require
                    # repeated body text or a new amending enactment.
                    repeated = body.startswith(lab.raw) and body[len(lab.raw):][:1].isspace()
                    if not repeated and '一部を次のように改正' not in ''.join(body.split()):
                        continue
                if not (caption or (('。' in body or body == '削除') and not re.search(r'[|\t]', body))):
                    continue
                in_table = False
        if in_table and gid == KO and not display and lab.kind == 'provision':
            continue
        if lab.kind == 'carried':
            standalone = False
        leading_commands = False
        out.append((a, b, lab))
    if points:
        out = _zh_points(out, points, A, hans=gid == HANS)
    if gid == HANT and not out:
        out = _notice(A)
    if gid in (HANS, HANT):
        out = _zh_dates(A, out, hans=gid == HANS)
        if gid == HANS:
            out = _pointers(A, _notice_sections(A, _imprints(A, out)))
        return _zh_contents(A, out, hans=gid == HANS)
    return out


def _zh_cuts(A, start, end, minimum):
    """In a notice the top point is already a node. Inside an article,
    parse all three depths. A Markdown designation and the identical one
    opening its body span a single item, starting at the display.
    """
    display_item = None
    finished = False
    # Numeric columns with hard spaces have no punctuation. Require
    # corroboration from a consecutive peer, not just a number in prose.
    column = {}
    if b'\xc2\xa0' in A[start:end]:
        candidates = [(p, m[1]) for p, text in _parts(A, start, end)
                      if (m := _INDENTED.match(text))]
        for (p, r), (q, s) in zip(candidates, candidates[1:]):
            if int(s) == int(r) + 1:
                column.update({p: r, q: s})
    for pos, line in _parts(A, start, end):
        if pos in column:
            yield pos, 2, column[pos], column[pos]
            finished, display_item = False, None
            continue
        t = line.strip()
        display = t.startswith('#')
        if display:
            t = t.lstrip('#').strip()
        key = None
        for level, pat in enumerate((_POINT, _SUB, _DIG)):
            if m := pat.match(t):
                raw = m[1]
                key = level, raw
                if level >= minimum and (display or display_item != key):
                    yield pos, level, raw, _num(raw) or raw
                break
        if (not key and finished and not display
                and t and re.match(r'[一-鿿「『“]', t)):
            # A fresh prose paragraph after a closed sentence (also the
            # return to article text after a list). Keep wraps, rows and
            # continuations after ; or : within their item.
            yield pos, minimum, '', ''
        display_item = key if display else None
        finished = t.rstrip('」』”）)').endswith(('。', '！', '？'))


def children(A, start, end, parent, child):
    _nest(A, start, end, parent, child, list(_zh_cuts(A, start, end, 1)))


def printed(raw, A, a, b):
    raw = (raw or '').strip()
    if raw and A.find(raw.encode(), a, b) >= 0:
        return dict(label_source='text', label_raw=raw)
    return dict(label_source='counted')


# Numbering styles at each level of an article. A plain decimal followed by
# an amount or a year + date separator is not a list marker.
_J_PARA = re.compile(r'^[0-9０-９]{1,2}(?:の[^　 \t]+)?(?:　|[ \t]+(?=[^円年月日\d\s]|年次|年金))')
_J_WRAPPED = re.compile(r'[0-9０-９]{1,2}　\r?$')
_J_OWN = re.compile(r'^[（(]([0-9０-９]{1,3})[)）]$')
_J_STOP = re.compile(r'^([0-9０-９]{1,2})[.．]\s+(?=\S)')
_K_PARA = re.compile(r'([①-⑳㉑-㉟㊱-㊿])|[（(](\d{1,3})[)）](?=\s|$)')
_K_INLINE = re.compile(r'^제\s*\d+\s*조(?:\s*의\s*\d+)?\s*(?:[（(](?!\d+[)）]).{0,120}?[)）]\s*)?')
_K_SUB = re.compile(r'^(\d{1,3}(?:의\d+)?)[.．](?!\d|\s*\d{1,2}\s*\.\s*\d{1,2}\s*\.)\s*(?=\S)')
_K_POINT = re.compile(r'^([가나다라마바사아자차카타파하])[.．]\s*(?=\S)')


def _parts(A, start, end):
    while start < end:
        q = A.find(b'\n', start, end)
        if q < 0:
            q = end
        line = A[start:q].decode('utf-8', 'replace')
        if line.strip():
            yield start, line
        start = q + 1


def japanese_field(A, pos, end, line):
    """Number field printed on a line of its own with the field space
    preserved. A bare page number or a row of empty table cells is not one.
    """
    # Some publishers omit the field space before a wrapped citation.
    # Require both a previous sentence (possibly followed by a caption)
    # and an initial statute or table reference; not a bare table column.
    if re.fullmatch(r'[０-９]{1,2}\r?', line):
        before = A[max(0, pos-480):pos].decode('utf-8', 'ignore').rstrip()
        if re.search(r'。[ \t]*(?:\r?\n+（[^（）\n]{1,64}）)?$', before):
            _, following = next(_parts(A, pos + len(line.encode()) + 1, end), (0, ''))
            if re.match(r'(?:別表$|[^、。，]{0,40}(?:条例|規則|法)(?:第|（))', following):
                return line.strip() + '　' + following.strip()
    if _J_WRAPPED.fullmatch(line.lstrip()):
        _, following = next(_parts(A, pos + len(line.encode()) + 1, end), (0, ''))
        if re.match(r'[一-龥ぁ-んァ-ン（(]', following.lstrip()):
            return line.lstrip().rstrip('\r') + following.strip()
    return line.strip()


def article_levels(gid, A, start, end, parent, child, *, block=False, supplement=False):
    """Nest numbered lines without inventing a printed 1 for an implicit first
    paragraph. A supplementary block is already a container with a heading;
    emit its text directly below it, including an unnumbered opening if present.
    """
    if gid not in GIDS:
        return
    if gid in (HANT, HANS):
        _nest(A, start, end, parent, child, list(_zh_cuts(A, start, end, 0)))
        return
    cuts = []
    # A printed number introducing changes governs the following operations.
    # Replacement lists within an operation do not change its nesting level.
    command_level, display = 0, None
    for pos, line in _parts(A, start, end):
        t = line.strip()
        if gid == KO:
            if t.startswith('#'):
                display = (pos, t.lstrip('#').strip())
                continue
            if pos != start and _ko_operation(t):
                if display and display[0] != start and t.startswith(display[1]):
                    cuts.append((display[0], command_level, None, 'amending_target'))
                cuts.append((pos, command_level, None, 'amending_text'))
                display = None
                continue
            display = None
            if not block and t.startswith('제') and (head := _K_INLINE.match(t)):
                t0 = t[head.end():]
                if _K_PARA.match(t0):
                    pos += len(line[:line.index(t) + head.end()].encode())
                    t = t0
            pats = (_K_PARA, _K_SUB, _K_POINT)
        else:
            if t.isdecimal():
                t = japanese_field(A, pos, end, line)
            if marker := _J_OWN.match(t) or _J_STOP.match(t):
                cuts.append((pos, 1, marker[1], _num(marker[1])))
            elif item := read_japanese_item(t):
                if _J_PARA.match(t):
                    if not supplement:
                        cuts.append((pos, 0, *item))
                elif t.startswith(('(', '（', '-')) or not item[0][0].isdecimal():
                    cuts.append((pos, 1, *item))
            continue
        for level, pat in enumerate(pats):
            if pat and (m := pat.match(t)):
                raw = next(r for r in m.groups() if r)
                if gid == KO and level == 0 and not raw.isdecimal():
                    label = str(int(unicodedata.numeric(raw)))
                else:
                    label = _num(raw) or raw
                cuts.append((pos, level, raw, label))
                if level == 0 or '다음과같이개정' in ''.join(t.split()):
                    command_level = min(level + 1, 2)
                break
    _nest(A, start, end, parent, child, cuts, block)


def _nest(A, start, end, parent, child, cuts, block=False):
    if block and (not cuts or A[start:cuts[0][0]].strip()):
        cuts.insert(0, (start, 0, '', ''))
    if not cuts:
        return
    if block and cuts[0][1] > 0:
        # A stand-alone enumerated list printed directly under 부칙.
        cuts = [(p, max(0, l - 1), r, n) for p, l, r, n in cuts]
    # Each child closes at its next peer or an ancestor's next peer.
    stack = [(-1, parent)]
    for i, (a, level, raw, label) in enumerate(cuts):
        while stack[-1][0] >= level:
            stack.pop()
        host = stack[-1][1]
        if a <= host['segments'][0][1]:
            continue
        if not (block and host is parent) and not host['segments'][0][3]:
            host['segments'][0][2:] = [a, 'lead_in']
        j = i + 1
        while j < len(cuts) and cuts[j][1] > level:
            j += 1
        b = cuts[j][0] if j < len(cuts) else end
        kind = ('paragraph', 'subparagraph', 'point')[level]
        ext = {'reading': 'numbered_item', 'label': label} if raw else {'reading': 'block_text'}
        if raw is None:
            ext = {'reading': label}
            if label == 'amending_target':
                kind = 'heading'
        n = child(kind, host, a, b, ext=ext, **printed(raw, A, a, b))
        stack.append((level, n))
