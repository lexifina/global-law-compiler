r"""Act context separate from the article span: never a decision citation, never a party link.

Candidates, not canonical keys. Six title witnesses from syria-law:التشريعات at REV.
For each blob, max and non-singletons in 1..max from counts of ^المادة (\d+)\s*$
(multiline); a positive count here is evidence only, not temporal resolution.
The 1947 directory contains only legislative decree 81, not decree 359.
"""
import re

REV = 'e78c17e8320a0667f9db56c40ab084b08f086f7a'
CAT = {
    'family': ('1953/قانون-59', '6475c6347ef34a5ea4ebcdbadd6a30f6f4640642', 308, {136}),
    'procedure': ('1953/مرسوم-تشريعي-84', '8d12fdf79d7e9462f036e2b5c4b83ed25ea827fa', 547, {526}),
    'penal': ('1949/قانون-148', '465a8b143479a280950b8d448d0ca94edbf89417', 756, {229, 321, 328, 539}),
    'civil': ('1949/مرسوم-تشريعي-84', 'ea1ccb578784c06c40d4077f887a2de0cac2d50c', 1130,
              {*range(57, 82), 478, 833, 869, 988}),
    'criminal': ('1950/قانون-112', 'aa81d9151b9e14297aedb4b021b415fa418ca479', 468,
                 {*range(238, 245), 246, 247, 249, 293, 345, 348}),
    'labour': ('1959/قانون-91', '4eaca1568d831e91560a227a565d0af6001b3951', 235, {74, 75, 123, *range(160, 188)}),
}
# Long forms first. No bare 'law', 'this law' or bare decision numbers.
NAMES = {
    'نظام العاملين في مؤسسة الطيران': None, 'قانون الأحوال الشخصية': 'family',
    'قانون أصول المحاكمات الجزائية': 'criminal', 'قانون أصول المحاكمات المدنية': 'procedure',
    'قانون أصول المحاكمات': 'procedure', 'قانون العقوبات العام': 'penal',
    'قانون العقوبات': 'penal', 'القانون المدني': 'civil', 'قانون العمل': None,
    'قانون البينات': None, 'قانون التأمينات الاجتماعية': None, 'قانون الأصول': None,
    'أصول جزائية': 'criminal', 'الأصول الجزائية': 'criminal', 'أصول مدنية': 'procedure',
    'أحوال شخصية': 'family', 'عقوبات': 'penal', 'مدني': 'civil', 'بينات': None,
}
NUMBER = r'(?:رقم +)?\d{1,4}(?: +(?:لعام|عام|لسنة) +\d{4})?'
DIRECT = re.compile(r'^[ \t]+(?:من +)?(' + '|'.join(map(re.escape, NAMES)) +
                    r'|(?:ال)?(?:قرار|مرسوم(?: التشريعي)?|قانون) +' + NUMBER + r')\b')
UNSAFE = re.compile(r' +(?:ال(?:مصر|لبنان|أردن|عراق|فرنس|عثمان|سعود|كويت|عسكر|اقتصاد|بحر|جزائ|خاص)|رقم|لعام|لسنة|\d)')
# A slash breadcrumb, immediately above this article on the same line only.
PATH = re.compile(r'((?:قانون العمل|قانون العقوبات|القانون المدني)?(?: *ـ *)?(?:المرسوم(?: التشريعي)? +)?'
                  r'رقم +\d{1,4} +لعام +\d{4}) */[^\n]{0,320}/ *$')
PAIRS = {('91', '1959'): 'labour', ('148', '1949'): 'penal', ('84', '1949'): 'civil',
         ('112', '1950'): 'criminal', ('84', '1953'): 'procedure', ('59', '1953'): 'family'}


def annotate(row, data):
    sha, a, b = row['span']
    tail = data[b:b+240].decode('utf8', 'ignore')
    m = DIRECT.match(tail)
    pair = None
    if m:
        if UNSAFE.match(tail[m.end():]):
            return
        title = m[1]
        start = b + len(tail[:m.start(1)].encode())
        code = NAMES.get(title)
        form = 'following'
    else:
        head = data[max(0, a-1000):a].decode('utf8', 'ignore').split('\n')[-1]
        m = PATH.search(head)
        if not m or 'مادة' in head[m.end(1):] or m[1].strip().startswith(('رقم', 'ـ')):
            return
        title = m[1]
        start = a - len(head[m.start(1):].encode())
        pair = tuple(re.findall(r'\d+', title))
        code = PAIRS.get(pair)
        form = 'heading_path'
    ext = row['ext']
    ext.update(act_span=[sha, start, start + len(title.encode())], act_form=form)
    if pair == ('359', '1947') and title.startswith('المرسوم'):
        ext.update(holdings_checked=True, catalogue='syria-law@' + REV + ':التشريعات/1947')
        row.update(resolution='not_held', explanation='Decree 359 absent from the pinned 1947 inventory')
    elif code:
        path, blob, high, holes = CAT[code]
        nums = [int(n) for n in re.findall(r'\d{1,6}', data[a:b].decode())]
        cand = dict(repository='syria-law', revision=REV, path='التشريعات/' + path + '.md', blob=blob)
        if len(nums) == 1:
            n = nums[0]
            cand.update(article=n, single_heading=1 <= n <= high and n not in holes)
        ext.update(holdings_checked=True, held_candidate=cand)
        row.update(explanation='Matching title or decree in national inventory; expression and temporal scope unverified')
    else:
        row.update(explanation='Act locator preserved; no unique dated work established')
