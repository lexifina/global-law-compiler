"""Conservative opt-in lexical guards. Input = one whole provision, not filtered hits."""
import re,json,sys
from decimal import Decimal,InvalidOperation
from itertools import groupby
from .engine import extract,loadcode
from .access import table
from .source import verify
from .batch import CASES,records


def guard(text,hits):
    """Never repair values by conjecture. Return copies; needs all sibling hits."""
    if not hits:return []
    lang=loadcode(hits[0]['doc']['lang']);out=[]
    refs=[(h['start'],h['end']) for h in hits if h['kind']=='reference']
    if lang=='ar':
        added=[]
        for h in hits:
            if h['kind']!='reference' or not re.fullmatch(r'المواد\s+\d+',h['raw']):continue
            b=h['end']
            while (m:=re.compile(r'[ \t]?،[ \t]?(\d+)(?![\w./-])').match(text,b)):
                i,b=m.span(1)
                if any(a<=i<j for a,j in refs):break
                refs.append((i,b))
                data=dict(h['data'],label=text[i:b],last=None,expects=None,expect_marker=None,scope='unspecified')
                added.append(dict(h,start=i,end=b,raw=text[i:b],data=data,reasons=['list_attachment'],flags=list(h['flags'])))
        if added:hits=sorted(hits+added,key=lambda r:r['start'])
    dates=[(h['start'],h['end']) for h in hits if h['kind']=='date']
    uncertain=[]
    if lang=='es':
        for h in hits:
            if h['kind']=='pair' and re.search(r'(?i)\b(?:coma|con|punto)\s*$',text[max(0,h['start']-16):h['start']]):
                uncertain.append((h['start'],h['end']))
    for h in hits:
        r=dict(h,data=dict(h['data']),reasons=list(h['reasons']));k=r['kind'];a=r['start'];b=r['end'];s=r['raw'];d=r['data'];reason=r['reasons'].append
        assert s==text[a:b] and h['doc']==hits[0]['doc']
        if k=='date' and lang=='es' and re.fullmatch(r'\d{1,3}\.\d{1,2}\.\d{1,2}',s):
            if any(i<=a and b<=j for i,j in refs) or re.match(r'\.?[ªº]',text[b:b+2]):continue
        if k=='reference':
            if lang=='it' and re.match(r'(?i)d\.?\s*lgs\.?\s',s) and any(a<i<b<j for i,j in dates):continue
            if lang=='fr' and d.get('level')=='article' and 'label_or_range' in r['reasons']:
                # Keep both interpretations. A hyphen is not proof of a range.
                m=re.search(r'\d+(?:-\d+)+$',s)
                if m:
                    extra=re.match(r'[ \t]+[A-Z](?!\w)',text[b:b+6]);b+=extra.end() if extra else 0
                    d.update(range_candidate=[d['label'],d['last']],label=text[a+m.start():b],last=None)
                    reason('compound_label_candidate')
            if lang=='es' and re.search(r'\d+\.\d+$',s) and re.match(r'\.[a-z](?!\w)',text[b:b+4]):
                b+=2;d['label']=str(d['label'])+text[b-2:b];reason('letter_suffix_candidate')
            r.update(end=b,raw=text[a:b])
        if k=='number' and (lang=='ar' and (a,b) in refs or 'reference_component' in h['flags'] or 'identifier_component' in h['reasons']):
            d['value']=None;reason('identifier_not_quantity')
        if any(a<j and i<b for i,j in uncertain) and k in ('number','pair','limit','deadline'):
            r['reasons'][:]=[v for v in r['reasons'] if v!='different_printed_values'];reason('possible_decimal_words')
            if k=='pair':d['word_value']=None
            else:
                d['value']=None
                if 'upper' in d:d['upper']=None
        if k=='pair' and d['word_value'] and d['digit_value']:
            try:equal=Decimal(d['word_value'])==Decimal(d['digit_value'])
            except InvalidOperation:equal=None
            d['numeric_equal']=equal
            if equal:r['reasons'][:]=[v for v in r['reasons'] if v!='different_printed_values']
        r['reasons']=sorted(set(r['reasons']));out.append(r)
    return out


def reviewed(text,lang='en',doc=None):return guard(text,extract(text,lang,doc))


def partition(subset):
    """Stream a single partition, rechecking the original side for each group."""
    stream=table(subset);packet=None
    if subset.startswith(('practice-','final-')):packet=CASES/(subset+'.parquet')
    if subset.startswith('v11-'):
        _,wave,panel=subset.split('-',2);packet=CASES/'v11'/wave/(panel+'.parquet')
    if packet:
        inputs=iter(records(packet));source=None
    for (cid,side,doc),rows in groupby(stream,lambda h:(h['case_id'],h['side'],h['doc'])):
        t=None
        if packet:
            while source is None or source['case_id']!=cid:source=next(inputs)
            assert source[side]==doc
            t=source['text' if side=='doc' else 'second_text']
        t,status=verify(doc,t);assert status=='verified'
        yield from guard(t,list(rows))

if __name__=='__main__':
    if len(sys.argv)==1:
        for line in sys.stdin:
            for row in reviewed(**json.loads(line)):print(json.dumps(row,ensure_ascii=False))
    elif len(sys.argv)==3 and sys.argv[2]=='--count':print(sum(1 for _ in partition(sys.argv[1])))
    elif len(sys.argv)==2:
        for row in partition(sys.argv[1]):print(json.dumps(row,ensure_ascii=False))
    else:raise SystemExit('usage: python -m facts.review [SUBSET [--count]]')
