"""Independent narrow controls on source digits and numeric dates; not gold labels."""
from collections import Counter
import re,json
from .audit import sample
from .source import verify
from .engine import extract

# Maximal decimal runs: include label/date components, but not runs attached
# to another digit by punctuation, spaces, fractional marks, or a sign.
RUN=re.compile(r'\d+')
JOIN=r'[\s.,/⁄:٬٫\-−–—．，\'’]+'
CAL=re.compile(r'(?<![\w.\-/])(?:(\d{4})([-./])(\d{1,2})\2(\d{1,2})|(\d{1,2})([-./])(\d{1,2})\6(\d{4}))(?!\w)')

def probe(by_language=None):
    d=Counter()
    for r,_ in sample():
        if by_language is not None:d=by_language.setdefault(r['id'][:2],Counter())
        text=r['text'];assert verify(r['doc'])==(text,'verified');d['provisions']+=1
        rows=extract(text,doc=r['doc']);nums={(x['start'],x['end']):x['data'] for x in rows if x['kind']=='number'}
        dates={(x['start'],x['end']):x['data'] for x in rows if x['kind']=='date'}
        for m in RUN.finditer(text):
            before=text[:m.start()];after=text[m.end():]
            if re.search(r'(?:\d'+JOIN+r'|[-−])$',before) or re.match(JOIN+r'\d',after):continue
            d['runs']+=1
            if m.span() not in nums:
                d['no_exact_run_span']+=1
                if any(a<=m.start() and z>=m.end() and v['form']=='ordinal' and
                       v['value']==''.join(str(int(char)) for char in m[0]) for (a,z),v in nums.items()):
                    d['same_digits_containing_ordinal']+=1
                continue
            v=nums[m.span()]['value']
            if v is None:d['unresolved']+=1
            elif v==''.join(str(int(char)) for char in m[0]):d['same_digits']+=1
            else:d['different']+=1
        for m in CAL.finditer(text):
            if m[1]:y,mo,day=map(int,m.group(1,3,4))
            else:
                day,mo,y=map(int,m.group(5,7,8))
                if day<=12 and mo<=12 and day!=mo:
                    d['ambiguous']+=1
                    x=dates.get(m.span())
                    if not x:d['ambiguous_no_exact_span']+=1
                    elif x['day'] is None and x['month'] is None and x['year']==y:d['ambiguous_deferred']+=1
                    else:d['ambiguous_resolved']+=1
                    continue
                if mo>12:mo,day=day,mo
            if not 1<=mo<=12 or not 1<=day<=31:continue
            d['order_controls']+=1
            x=dates.get(m.span())
            if not x:d['no_exact_date_span']+=1
            elif (x['year'],x['month'],x['day'])==(y,mo,day):d['same_components']+=1
            else:d['different_components']+=1
    return d if by_language is None else sum(by_language.values(),Counter())

if __name__=='__main__':print(json.dumps(probe(),sort_keys=True))
