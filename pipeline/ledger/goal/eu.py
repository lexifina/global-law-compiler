"""Date asserted OF a cited EU act, not implementation date or Official Journal date."""
import re,datetime as dt
# Casefold via RE rather than transform text, since offsets identify the source provision.
months={
'en':'january february march april may june july august september october november december',
'de':'januar februar märz april mai juni juli august september oktober november dezember',
'es':'enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre',
'fr':'janvier février mars avril mai juin juillet août septembre octobre novembre décembre',
'it':'gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre',
'nl':'januari februari maart april mei juni juli augustus september oktober november december',
'ro':'ianuarie februarie martie aprilie mai iunie iulie august septembrie octombrie noiembrie decembrie',
'pl':'stycznia lutego marca kwietnia maja czerwca lipca sierpnia września października listopada grudnia',
'pt':'janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro'}
month={w:i for l in months.values() for i,w in enumerate(l.split(),1)}
month['maerz']=3
DATE=rf"(?P<day>\d{{1,2}})(?:er|º|°|st|nd|rd|th|\.)?\s+(?:de\s+)?(?P<month>{'|'.join(month)})\s+(?:de\s+)?(?P<year>(?:19|20)\d{{2}})(?!\d)"
series=r'UE|EU|EC|CE|EEC|CEE|EG|EWG|WE|EWG|EEG|W[Ee]|EGKS|Euratom|CEEA|Euratom,\s*UE'
KIND=r'directives?|directiv[aeiă]|direttiv[ae]|richtlinie|richtlijn|dyrektyw[ayę]|regulations?|r[eè]glements?|reglamento|regolament[oi]|regulamentul|regulamento|verordnung|verordening|rozporządzeni[aeu]'
# Binding national citation grammar. A trailing year in old regulations refers to the series, not adoption.
citation=re.compile(rf'''(?ix)\b(?P<kind>{KIND})\b\s+
 (?:de\s+la\s+commission\s+|du\s+conseil\s+|d['’]exécution\s+|délégué\s+|delegad[oa]\s+|wykonawcze\s+|delegowane\s+|komisji\s+|rady\s+|parlamentu\s+europejskiego\s+i\s+rady\s+)?
 (?:\(\s*(?P<p>{series})\s*\)\s*)?
 (?:n(?:o|r|°|º|\.|umer)?\.?[º°]?\s*)?
 (?P<a>\d{{1,4}})\s*/\s*(?P<b>\d{{1,4}})(?:\s*/\s*(?P<s>{series}))?(?![\w/])''')
# No unbounded wildcards over role terms or intervening citations.
org=r'''(?:of\s+the\s+(?:council|commission|european\s+parliament)(?:\s+and\s+of\s+the\s+council)?|d[eu]\s+(?:la\s+commission|conseil|parlement\s+européen)(?:\s+et\s+du\s+conseil)?|de\s+la\s+comisión|del\s+(?:consejo|parlamento\s+europeo|consiglio)(?:\s+(?:y|e)\s+del\s+(?:consejo|consiglio))?|della\s+commissione|d(?:er|es)\s+(?:kommission|rates|europäischen\s+parlaments)(?:\s+und\s+des\s+rates)?|komisji|rady|parlamentu\s+europejskiego\s+i\s+rady|van\s+(?:de\s+(?:commissie|raad)|het\s+europees\s+parlement)(?:\s+en\s+de\s+raad)?|a\s+consiliului|a\s+comisiei|do\s+conselho)'''
attr=re.compile(rf'(?ix)\s*,?\s*(?:{org}\s*,?\s*)?(?:of|du|del?|vom|van|din|z\s+dnia)\s+{DATE}')
implement=re.compile(r'(?i)\b(?:implement(?:ing|s|ation|ed)?|transpone|transpos(?:e[ds]?|ing|ition|ition\s+de|ición|ar|ição)|attuazione|attua|recepimento|umsetzung|durchführung|omzetting|uitvoering|wdraża|wykonuje|transpun[eă]|transpunerea|incorpora(?:ción)?)\b')
def resolve(m):
 isdir=m['kind'].lower().startswith(('di','ri','dy'));a,b=int(m['a']),int(m['b'])
 if bool(m['p'])==bool(m['s']):return
 if isdir:
  if m['s'] and len(m['a'])==2:a=a+1900 if a>=57 else 0
  if m['p'] and a<2015:return
  year,idx=a,b
 else:
  if not m['p']:return
  if 2015<=a<=2026 and not (1958<=b<2015 or (len(m['b'])==2 and 57<=b<=99)):year,idx=a,b
  elif b<2015 and not 2015<=a<=2026:
   if len(m['b'])==2:b=b+1900 if b>=57 else 0
   year,idx=b,a
  else:return  # year-order ambiguity
 if not 1958<=year<=2026 or idx==0:return
 return '3'+str(year)+('L' if isdir else 'R')+f'{idx:04d}'
def find(t,reg,lang):
 if lang not in months:return
 prev=0
 for m in citation.finditer(t):
  lo=prev;prev=m.end();k=resolve(m)
  if not k or k not in reg:continue
  hit=attr.match(t,m.end(),m.end()+185); observed=None
  if hit:
   try:observed=dt.date(int(hit['year']),month[hit['month'].lower()],int(hit['day'])).isoformat()
   except (KeyError,ValueError):hit=None
  register=reg[k][0];end=hit.end() if hit else m.end()
  lead=re.split('[;.!?\\n]',t[max(lo,m.start()-94):m.start()])[-1]
  cue=implement.search(lead)
  yield dict(celex=k,start=m.start(),end=end,relation='implementation_cue' if cue else 'citation',observed=observed,adopted=register,verdict='no_date' if not observed else 'same' if observed==register else 'different')
