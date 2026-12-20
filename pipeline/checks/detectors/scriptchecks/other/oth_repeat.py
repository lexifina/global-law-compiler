# Conjunctions or a statutory formula in continuous Thai spelling, not the possessive ของ.
import re
rx=re.compile(r'(และ|หรือ|แห่งพระราชบัญญัติ)\1')
def matches(text,lang):
 if lang=='th':
  for m in rx.finditer(text):
   if text.count(m[0])==1 and m[1]*3 not in text:yield m.span()
