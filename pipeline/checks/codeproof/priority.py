"""Original, side-effect-free queue hints. Never a decision about an instrument.
For a source-verified masked clip only. Does not require the private trial adapter.
"""
import re
from collections import Counter
from dataclasses import dataclass

@dataclass(frozen=True)
class Hints:
    replay: bool
    unit: bool
    mutation: bool

# Markers retained in the structural transcript: indentation, wrapping, terminal.
_LABEL=re.compile(r'^(→?)(\(?)(\w{1,4})([.)])\s')

def _list(body):
    out=[]
    for item in body.split(' / '):
        m=_LABEL.match(item.strip()+' ')
        if m:
            indent,opening,label,end=m.groups()
            out.append(((indent,opening,end),label,item.strip()[m.end():].strip()))
        else:out.append((None,None,''))
    return out

def _run(rows,label):
    return [i for i,(_,l,_) in enumerate(rows) if l==label]

def _inc(label,d):
    if label.isascii() and label.isdigit() and int(label)+d>0:return str(int(label)+d)
    if len(label)==1 and label.isascii() and label.isalpha() and chr(ord(label)+d).isalpha():return chr(ord(label)+d)
    return None

def _seq(h,s):
    rows=_list(s); ii=_run(rows,h)
    replay=len(ii)==2 and all(rows[i][2] for i in ii) and rows[ii[0]][2]!=rows[ii[-1]][2]
    if len(ii)!=2:return Hints(replay,False,False)
    i,j=ii; fmt=rows[i][0]
    # Unit: exactly consecutive peers, not a scope reset, with a supporting neighbour.
    prev=i>0 and rows[i-1][:2]==(fmt,_inc(h,-1))
    nxt=j+1<len(rows) and rows[j+1][0]==fmt and rows[j+1][1] in (_inc(h,1),_inc(h,2))
    unit=(j==i+1 and rows[j][0]==fmt and (prev or nxt) and not rows[i][2].rstrip(' /').endswith(':'))
    # Intervention: relabel either member +/- one. A local successor check must
    # recover a run of at least three; changing a non-label character must not.
    left=max(i-1,0);right=min(len(rows),j+2)
    def good(rs):
        win=rs[left:right]
        return (len(win)>=3 and all(f==fmt for f,_,_ in win) and
                all(_inc(a[1],1)==b[1] for a,b in zip(win,win[1:])))
    def edit(k,d):
        f,l,t=rows[k]; u=_inc(l,d)
        if not u:return False
        changed=rows[:];changed[k]=(f,u,t)
        return good(changed) and not any(row[:2]==(f,u) for row in rows)
    control=rows[:]; f,l,t=control[i];control[i]=(f,l,t+'!')
    mut=(not good(rows) and not good(control) and (edit(i,-1) or edit(j,1)))
    return Hints(replay,unit,mut)

# A single right mark after a bare token can be a list or a reference.
_MARK=re.compile(r'(?<![\w(])(?:\d{1,3}|[a-zA-Z]|[ivxIVX]{2,4})\)')
def _unpaired(s):
    opens=[]; closes=[]
    for i,c in enumerate(s):
        if c=='(':opens.append(i)
        if c==')':
            if opens:opens.pop()
            else:closes.append(i)
    return opens,closes

def _par(h,s):
    m=re.fullmatch(r'(opening|closing) \((\d+), (\d+)\)',h)
    if not m:return Hints(False,False,False)
    right=m[1]=='closing'; c=')' if right else '(';a,b=_unpaired(s)
    points=b if right else a
    replay=(len(a)+len(b)==len(points)==1 and (s.count('('),s.count(')'))==(int(m[2]),int(m[3]))
            and (not right or not any(x.end()-1 in b for x in _MARK.finditer(s))))
    # Directional cut: an opposite mate may still be just outside the view.
    side=s.startswith('…') if right else s.endswith('…')
    unit=(not side and len(s.split())>=5 and not re.search(r'[|\t]|\.{3}|[.·_]{4}',s)
          and not re.match(r'(?:□|\d+|[a-z])\)\s',s) and (s.endswith(('.',':',';','!','?','。','»','.”')) or right))
    # Independent grammar: round & square delimiters nest, no bare empty
    # groups, embedded content on both sides. One edit changes delimiter, a
    # neutral letter edit must leave a parse failure. No text is returned.
    def parse(text):
        stack=[]
        for i,v in enumerate(text):
            if v in '([':stack.append((v,i))
            elif v in ')]':
                if not stack:return False
                u,j=stack.pop()
                if (u+v not in ('()','[]')) or not text[j+1:i].strip():return False
        return not stack
    def heals(i):
        if not s[:i].strip() or not s[i+1:].strip():return False
        if c=='(' and s[i+1] in '.,;:':return False
        return parse(s[:i]+s[i+1:]) and not any(z.end()-1==i for z in _MARK.finditer(s))
    control=re.sub(r'\w','~',s,count=1)
    mut=(control!=s and not parse(s) and not parse(control) and any(heals(i) for i in points))
    return Hints(replay,unit,mut)

# Conservative small lexicon. These are questions worth testing, not rules of law.
_CUES={k:set(v.split()) for k,v in {
    'en':'a an the of and or on in to for at with from by under shall may must be is are as any this',
    'nl':'het een de van in door met op indien', 'de':'und oder der zu das von in mit den dem',
    'es':'la el las los por para de del con en y o un una',
    'fr':'la le les de des du à dans pour par et ou un une au',
    'pt':'o a os as em com de da do dos das e para por na no',
    'it':'la lo il gli i un in e o dei di del per', 'ca':'la el les els de del i amb per',
    'ro':'de din și în la cu pentru sau', 'ru':'в к из до и о или на от с для',
    'uk':'у в до і для на з та', 'da':'og i til med den eller', 'nb':'og i til av eller',
    'sv':'och i till av eller', 'hu':'a az és vagy', 'sq':'në dhe ose të',
    'is':'og eða í með', 'et':'ja või ning', 'tr':'ve veya ile bir', 'lt':'ir arba į',
    'lv':'un vai ar', 'hr':'u za i ili', 'bs':'u za i ili', 'vi':'và của hoặc tại'
}.items()}
_WORD=re.compile(r'[^\W\d_]+')

def _dup(h,s,lang):
    pair=h.split(); visible=len(pair)==2 and pair[0]==pair[1] and bool(_WORD.fullmatch(pair[0]))
    tokens=list(_WORD.finditer(s)); w=pair[0] if pair else ''
    loc=[(a.start(),b.start(),b.end()) for a,b in zip(tokens,tokens[1:])
         if a[0]==b[0]==w and s[a.end():b.start()].isspace()]
    replay=visible and len(loc)==1 and w.islower()
    # Unit: both flanks in the same clause, no list/quote/edge at the pair,
    # and not a token known to serve two adjacent roles in this language.
    before,sep,after=s.partition(h)
    ambiguous={'nl':{'die','dat'},'de':{'die','der'},'en':{'that','had','do','will'},
               'fr':{'en','que'},'es':{'que','como'},'pt':{'que'},'bs':{'da'},'hr':{'da'}}
    unit=bool(sep and h!='□ □' and w.lower() not in ambiguous.get(lang,set()) and
              re.search(r'\w\s+$',before) and re.match(r'\s+\w',after))
    # Test a different predicate: count collisions of clause joiners/articles
    # anywhere in the clip. One deletion must clear the whole passage; a one-
    # character change outside the pair should keep the same collision map.
    vocab=_CUES.get(lang,set())
    def collisions(text):
        a=re.findall(r'\w+|[^\w\s]',text.lower())
        return Counter(u for u,v in zip(a,a[1:]) if u==v and u in vocab)
    mut=False
    if loc:
        i,j,k=loc[0];fault=collisions(s); control=s[:k]+re.sub(r'\w','~',s[k:],count=1)
        mut=bool(fault and control!=s and collisions(control)==fault and not collisions(s[:i]+s[j:]))
    return Hints(replay,unit,mut)

def hints(k,lang,clip):
    """Input 'question | masked body', kind seq/par/dup. False = keep in fallback."""
    h,sep,s=clip.partition(' | ')
    if not (sep and h and s and len(clip)<4096):return Hints(False,False,False)
    if k=='par':return _par(h,s)
    if k=='seq':return _seq(h,s)
    if k=='dup':return _dup(h,s,lang)
    return Hints(False,False,False)
