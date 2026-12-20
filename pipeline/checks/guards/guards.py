"""Local deterministic screens, not proof of an error or permission to send.
Offsets are Unicode [a,b) in the exact, unflattened provision. For an old
observation without offsets, locate the quoted expression first. References
can use the observation's original citation-context field instead.
"""
from pathlib import Path
from dataclasses import dataclass
from urllib.parse import unquote
from unicodedata import normalize
import re, hashlib, json

KINDS = dict(dup='Repeated word', num='Numbers and dates', par='Punctuation',
             seq='List numbering', eu='Dead references', dead='Dead references',
             gap='Wording', other='Wording')
KEEP = 'keep', 'clear'
def kind(x):
    return KINDS.get(x.get('k'), x.get('kind'))

def origin(x):
    """Positive format clues win over an intermediate .md/.html extension.
    'source' means format/provenance, not the ledger source identifier.
    """
    s = unquote(' '.join(str(x.get(k) or '') for k in
                        ('source','file','url','quality','format','text_source'))).lower()
    u = (x.get('unit') or '').lower()
    if x.get('ocr') or re.search(r'(?<![a-z])(?:ocr|scans?|scanned|tesseract|abbyy)(?![a-z])',s):
        return 'ocr'
    if u == 'ag' and re.search(r'(?:^|/)revised[-_ ]edition/',s):
        return 'ocr'
    if ('pdf' in s or 'faolex.fao.org' in s or 'indiacode-sweep' in u or
        (u=='in' and '/gazette/' in s) or (u in ('ag','ne') and '.md' in s)):
        return 'pdf'
    if x.get('pinned') or re.search(r'(?<![a-z])(?:born.digital|xml|x?html?|akn)(?![a-z])',s):
        return 'digital'
    return 'unknown'

BREAK = re.compile(r'[\r\n\t\f\v\x85\u2028\u2029|│¦‖#\ufffd]|[^\S\n]{3,}')
HEAD = re.compile(r'(?i)\b(?:page\s*\d+|running head(?:er)?|side[- ]?note|margin(?:al)? (?:head|note)|header|folio\s*\d+|column\s*\d+|heading|gazett?e)\b')
CAP = r'[A-Z][a-z]{2,}'
LETTER = re.compile(r'[^\W\d_]')

def span(x,t):
    a,b=x.get('a'),x.get('b')
    if type(a) is int and type(b) is int and 0<=a<b<=len(t):
        return a,b
    return None

def margin(x,t):
    k=kind(x)
    if k not in ('Repeated word','Numbers and dates','List numbering') or origin(x) not in ('pdf','ocr'):
        return KEEP
    if k=='List numbering':
        # Two interleaved columns or a displaced vertical column of labels.
        # Require repeated, displaced label starts. Long gaps alone also
        # occur in ordinary indentation, page furniture and justification.
        if re.search(r'[ \t]{18,}(?:\d{1,3}|[^\W\d_])[.)]\s',t):
            columns=re.finditer(r'[ \t]{18,}(?:\d{1,3}|[^\W\d_])[.)]\s',t)
            if next(columns,None) and next(columns,None):return 'drop','margin:list-columns'
        return KEEP
    if not span(x,t): return 'drop','margin:missing-span'
    a,b=span(x,t)
    v=t[a:b]
    if len(v)>360 or BREAK.search(v) or HEAD.search(v): return 'drop','margin:split'
    if k=='Repeated word' and not re.fullmatch(r'(\S+)\s+\1',v,re.I):
        return 'drop','margin:not-pair'
    l=re.split('[\n\r\x85\u2028\u2029\f]',t[max(0,a-68):a])[-1]
    r=re.split('[\n\r\x85\u2028\u2029\f]',t[b:b+68])[0]
    # Gaps elsewhere, including indent and ragged right margin, are
    # not breaks *inside* the pair/date. Examine the same column only.
    l=re.split(r'[ \t]{3,}|[|│¦‖\t]',l)[-1];r=re.split(r'[ \t]{3,}|[|│¦‖\t]',r)[0]
    if not (LETTER.search(l) or LETTER.search(r)):
        return 'drop','margin:isolated'
    w=l[-32:]+v+r[:32]
    if (HEAD.search(w) or (w.isupper() and re.search(r'\b[A-Z]{3,}\s+[A-Z]{2,}\b',w))
        or x.get('layout') in ('heading','margin','header','columns','table')):
        return 'drop','margin:layout'
    # A detached title interrupting a citation; a caption between the
    # ordinal and month; a numbered interline rubric embedded in prose.
    if (re.search(r'(?:\d\)|\()\s*'+CAP+r'\s*$',l) or
        re.match(r'\s*(?:rule|section|article)[- ]?\d+\s+'+CAP+r'\b',r) or
        (re.search(r'(?i)\b(?:day|month|year)\s*$',l) and re.fullmatch(r'\s*'+CAP+r'\s*',r))):
        return 'drop','margin:inline-heading'
    return KEEP

GAZ = re.compile(r'(?i)gazett?|gazzett|gaceta\s+oficial|gazeta|journal\s*officiel|di[áa]rio\s+(?:da república|oficial)|official\s*(?:journal|bulletin)|bolet[ií]n\s+oficial|dziennik\s+ustaw|staatsblad|monitorul oficial|amtsblatt')

def gazette(x,t):
    if kind(x)!='Numbers and dates': return KEEP
    if not span(x,t): return 'drop','gazette:missing-span'
    a,b=span(x,t)
    s=normalize('NFKC',t[max(0,a-110):b+110])
    # An ordinary in-sentence citation of a journal is not its masthead.
    if x.get('layout')=='header':return 'drop','gazette:header'
    if GAZ.search(s):
        line=normalize('NFKC',t[max(0,a-96):a].split('\n')[-1]+t[a:b]+t[b:b+96].split('\n')[0])
        if ((GAZ.search(line) and re.search(r'\b[A-Z]{3,}\s+[A-Z]{3,}\b|[\[\]|\f]|(?i:g[a-z]+ett?e)\s+\d+',line))
            or ('\n' in t[a:b] and GAZ.search(s)) or
            (re.search(r'(?i:\b(?:vol(?:ume)?|no|page|number|issue|part|supplement|folio)\.?\s*\d)',s)
             and (line.strip().isupper() or line.strip()==t[a:b].strip()))):
            return 'drop','gazette:masthead'
    return KEEP

# Fixed word-membership table: lowercase 3..30 letter forms from Vim's
# English :spelldump, stripped of flags; sorted BLAKE2b-64, no source texts.
blob=Path(__file__).with_name('en.hash').read_bytes()
if hashlib.sha256(blob).hexdigest()!='3999aa184774bb7f2bb0edb8512312fe9037ac0e0f1ca60d60217f4d0df232fe':
    raise ValueError('word table')
LEX=frozenset(blob[i:i+8] for i in range(0,len(blob),8))
del blob

def word(x,w):
    if w in x.get('lexicon',()): return True
    # Roman numerals are accepted by the spell checker, but are not words.
    if re.fullmatch('l?x{0,3}(?:ix|iv|v?i{0,3})',w): return False
    if (x.get('lang') or 'en').split('-')[0]=='en':
        return w in ('of','to','at','it','if','is') or hashlib.blake2b(w.encode(),digest_size=8).digest() in LEX
    return w in ('le','la','loi','les','fait','tout','tous','est','et','du','il','ils','ont','dans','für','laut','ist','mit','als','auf','teil','het','tot','los','las','el','del','la','todas','al','art','paragraf')

def unmatched(t):
    for op,cl in zip('([{',')]}'):
        stack=[]
        for m in re.finditer('['+re.escape(op+cl)+']',t):
            if m[0]==op: stack.append(m.start())
            elif stack: stack.pop()
            else: yield m.start()
        yield from stack

def brackets(x,t):
    if kind(x)!='Punctuation': return KEEP
    fmt=origin(x)
    if fmt=='ocr': return 'drop','brackets:ocr'
    ab=span(x,t)
    # The input is an unmatched-bracket finding. For older clips without
    # one flagged glyph, infer the unmatched positions from that clip.
    ix=[ab[0]] if ab and ab[1]==ab[0]+1 and t[ab[0]] in '()[]{}' else unmatched(t)
    for i in ix:
        l=normalize('NFKC',t[max(0,i-32):i]).lower()
        r=normalize('NFKC',t[i+1:i+33]).lower()
        if fmt=='pdf' and t[i] in ')]}' and i<110 and not re.search(r'[\[({]',t[:i]) and re.match(r'\s*[.;]\s*(?:\n|$)',r):
            return 'drop','brackets:cut-left'
        a=re.search(r'[^\W\d_]*$',l)[0]; b=re.match(r'[^\W\d_]*',r)[0]
        if not a and not b: continue
        # 'a) ... b) ...' are list markers, not parts of word tokens.
        if (t[i] in ')]}' and len(a)==1 and not b and re.match(r'\s',r)
            and re.search(r'(?m)^\s*[^\W\d_][)\]}]\s',t) and
            len(re.findall(r'(?<!\w)[^\W\d_][)\]}]\s',t))>=2):continue
        if any(word(x,a+c+b) for c in 'tlf') or (a,b) in {('th',''),('','e'),('','he'),('','hat')}:
            return 'drop','brackets:letter'
    return KEEP

TITLE=re.compile(r'(?i)\b(?:loi|règlement|arrêté)\s+du\b.{0,85}?\b(?:transposant|portant transposition|portant mise en œuvre)\b|\b(?:an act to (?:implement|transpose)|gesetz zur umsetzung|title of (?:the )?(?:act|law|directive)|intitulé de (?:la |l[’\x27]))')
NOTE=re.compile(r'(?i)\b(?:annex(?:e|es)?|appendix|anhang|anlage|lisa)\b.{0,45}?\b(?:informati(?:v\w*|f|onal)|informatorisch\w*|teabeks)\b|\b(?:informati(?:ve|onal)|informatorisch\w*)\s+(?:annex|appendix|anhang)\b')
CONT=re.compile(r'(?i)\b(?:shall (?:continue to (?:apply|have effect)|remain in force)|continues? to (?:apply|have effect)|(?:remains?|kept) in force|(?:reste\w*|demeure\w*) (?:en vigueur|applicable\w*)|continue\w* (?:de s[’\x27]appliquer|à s[’\x27]appliquer)|daran anschlie[ßs]+ende\w* folgeprogramm\w*|(?:gilt|gelten) (?:weiter|fort)|weiterhin anzuwenden|jääb kehtima|kohaldatakse jätkuvalt)\b')
SOURCES=re.compile(r'(?i)(?:^|[.:;\n])\s*(?:list of sources|bibliograph\w*|sources|references|quellen(?:verzeichnis)?|références bibliographiques|allikad)\s*(?:[:\n]|$)|(?:^|[.\n])\s*\d{1,2}[.)]?\s+(?:nõukogu|euroopa (?:parlamendi|komisjoni))\s+.{0,190}?\((?:eüt|elt)\s+l\s*\d+')

def references(x,t):
    if kind(x)!='Dead references' or x.get('also_operative'): return KEEP
    where=str(x.get('location') or x.get('layout') or '').lower().replace('_',' ')
    if where in ('title','bibliography','source list','list of sources','informative annex'):
        return 'drop','references:'+where
    if x.get('continuation'): return 'drop','references:continuation'
    ab=span(x,t)
    s=t[max(0,ab[0]-205):ab[1]+205] if ab else t
    s=normalize('NFKC',s)
    if SOURCES.search(s):return 'drop','references:sources'
    s=' '.join(s.split())
    if NOTE.search(s):return 'drop','references:informative'
    if TITLE.search(s):return 'drop','references:title'
    if CONT.search(s):return 'drop','references:continuation'
    return KEEP

GUARDS=(gazette,margin,brackets,references)
def screen(x,t):
    for f in GUARDS:
        result=f(x,t)
        if result[0]=='drop':return result
    return KEEP
