import re
lex=dict(ar='في|على|إلى|عن|إلى جانب|على أن|في إطار|في حدود|في أجل|على معنى|بمقتضى هذا|بأحكام هذا|حسب مقتضيات|من هذا|من هذه|طبقا لأحكام|طبقا لمقتضيات|عملا بأحكام|في صورة|في حالة|على أساس|عن طريق|على مستوى|من قبل|عند الاقتضاء|على الأقل|على الأكثر|من تاريخ|ابتداء من|بداية من|يتعين على|يجب على|لا يمكن|يمكن أن|يجب أن|لا يجوز|لا تقل|لا تتجاوز|بصفة خاصة|فيما يتعلق|فيما يخص',ca='de la|de les|en el|en la|en les|en els|per a|per la|per les|a la|a les|a partir de|d’acord amb|en cas de|en el termini de|en virtut de|que es|de conformitat amb|per part de',gl='de acordo co|de acordo coa|no caso de|de conformidade co|en relación co|en virtude de|no prazo de|a partir de|para a|para o|que se|polo que|por parte de')
pat={l:re.compile(r'(?<![\w-])('+s+r') \1(?![\w-])') for l,s in lex.items()}
def detect(t,l):
 if l not in pat:return []
 out=[]
 for m in pat[l].finditer(t):
  a,b=m.span();x=t[max(0,a-60):a];y=t[b:b+60]
  if not re.search(r'[^\W\d_]{2,} $',x) or not re.match(r' [^\W\d_]{2,}',y):continue
  if re.search(r'[|\t\ufffd_]|\.\.|  |\d{5}',x[-16:]+m[0]+y[:16]) or t.count(m[0])!=1:continue
  if l=='ar' and (not re.search('[ء-ي] $',x) or not re.match(' [ء-ي]',y)):continue
  out.append((a,b,100 if ' ' in m[1] else 85))
 return out
