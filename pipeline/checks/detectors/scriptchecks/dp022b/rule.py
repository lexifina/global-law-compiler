import re
def detect(t,arts):
 m=re.match(r'[^\n]{0,55}\bartikel (\d+\.\d+) van de Omgevingswet genoemde criteria\b',t)
 if not m or re.search('overgangs|vervallen|voorheen|historisch|ingetrokken',t,re.I):return
 code=m[1].replace('.','-');ch=code.split('-')[0]+'-'
 if any(i.split('~')[0]==code for i in arts) or not any(i.startswith(ch) for i in arts):return
 alt='artikel '+m[1]+' van het Omgevingsbesluit genoemde criteria'
 j=t.find(alt,m.end())
 if 0<j<400 and '\n' in t[m.end():j] and t.count(alt)==1:yield t[:j+len(alt)]
