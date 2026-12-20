import json,re,sys
pair=r'([0-9]+) +([0-9]+)'
rx=re.compile(r'#eval +check +1 +'+pair+r'\nexample +: +check +1 +'+pair+r' += +(true|false) +:= +by +decide')
for line in sys.stdin:
    number,raw=json.loads(line)
    m=rx.fullmatch(raw)
    if not m:
        print(number,'?');continue
    pins=tuple(map(int,m.group(1,2))); vals=tuple(map(int,m.group(3,4)))
    reasons='B' if pins!=vals else ''
    if len(set(vals))!={'true':1,'false':2}[m[5]]:reasons+='S'
    print(number,reasons or '-')
