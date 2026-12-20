"""Cheap negative screens for unread census; only on known pattern versions.
Use Unicode-insensitive literal prefixes from branches; a hit always calls
the original expression. For special cases fall back to the originals.
"""
from test_guards import tax,extra,patt,metadata,restricted,hashlib,re
import re._parser as pr
import regex

def _prefixes(seq):
    choices=['']
    for op,v in seq:
        if op==pr.AT:continue
        if op==pr.LITERAL:choices=[s+chr(v) for s in choices]
        elif op==pr.IN and all(k==pr.LITERAL for k,x in v):choices=[s+chr(x) for s in choices for k,x in v]
        elif op==pr.BRANCH and choices==[''] and len(v[1])>2:
            return sum([_prefixes(sub) for sub in v[1]],[])
        else:break
    return choices

def _trie(seq):
    if '' in seq:return ''
    alts=[re.escape(h)+_trie({s[1:] for s in seq if s[0]==h}) for h in sorted(set(x[0] for x in seq))]
    return alts[0] if len(alts)==1 else '(?:'+'|'.join(alts)+')'

# Pin versions as empty-prefix branches are accounted for manually below.
assert __debug__ and [hashlib.sha256(p.pattern.encode()).hexdigest()[:16] for p in (tax,extra,patt)]==['684499520eeca8f5','b705432f8f66bac6','aea8fafa8bf40ef5']
_t,_e,_p=(_prefixes(pr.parse(p.pattern,0)) for p in (tax,extra,patt))
assert '' not in _t and _e.count('')==1 and _p.count('')==3
# extra: (^|[/_-])tax($|[/_-]) also requires 'tax'.
_meta=re.compile(_trie(set(_t+_e+['tax'])-{''})).search
# patt: \w*passport\w*, 5 or 9 digits. First branch requires \b;
# e-mail addresses and http(s) may start anywhere. Check digit candidates
# in the original regex module, as its Unicode tables differ from re's.
_priv=regex.compile(r'\b'+_trie(set(_p)-{'','@','http'})).search
_digit=regex.compile(r'\d{5}|(?:\d[ /\-.:]?){9}').search
# No language-dependent case conversion for private terms. Use regex's
# original case folding and boundaries; non-literal branches checked above.
_priv=regex.compile(_priv.__self__.pattern,regex.I).search
_http=regex.compile('http|passport|@',regex.I).search
# Build a metadata filter over exactly the same character classes as re.I.
# Expand the rare case exceptions using re._casefix and _sre against
# every codepoint; use the lower-case trie for the ordinary case.
from re._casefix import _EXTRA_CASES
import _sre
_chars=set(''.join(_t+_e))
assert all(x==x.lower() for x in _chars)
_special=set(chr(c) for c in _EXTRA_CASES if any(chr(k) in _chars for k in _EXTRA_CASES[c]))
_special.update(chr(c) for c in range(0x110000) if chr(_sre.unicode_tolower(c)) in _special or
                chr(c).lower()!=chr(_sre.unicode_tolower(c)))
_special.update('İΣ')
_rare=re.compile('['+re.escape(''.join(_special))+']').search

def quick(s):
    if not s.isascii() and _rare(s):return metadata(s)
    return bool(_meta(s.lower()) and metadata(s))

def shield(s):
    if quick(s):return True
    return bool((_priv(s) or _http(s) or _digit(s)) and patt.search(s))
