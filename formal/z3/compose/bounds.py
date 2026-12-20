"""Consume a whole upper tail or abstain on residual size language."""
from prose import rx,N
import re
hi=r'(?:not more than |no more than |not exceeding |at most |(?:up to )?a maximum of |up to |nor more than )('+N+r')'
connector=r'(?:[,;]?\s*)(?:but |and )?'
upper=rx(connector+hi)
repeated=rx(connector+hi+' (?:members|persons)\\b')
prefix=rx(r'(?:other )?(?:persons|members)\b'+connector+hi)
# Deliberately conservative including written-out numbers. Beyond sentence
# punctuation scan only inside the item, not other sentences or sub-clauses.
qualifier=rx(r'\b(?:'+N+r'|not|nor|no (?:more|less|fewer)|neither|(?:more|less|fewer|greater|smaller) than|at (?:most|least)|minimum|maximum|up to|plus|additional|further|exceed\w*|limit|limited to|between|other (?!independent members|persons?\b|members?\b)|together with|hundred|thousand)\b|\d')
def rest(t):return re.split(r'\.(?:\s|$)|;|:|\(\d+\)',t,1)[0]
def parse(t):
 m=upper.match(t) or prefix.match(t)
 z=t[m.end() if m else 0:]
 # An internal subset is not an extra seat. Remove just its quantifier.
 z=re.sub(r'(?i)\b(?:at least )?'+N+r' of whom\b','',z)
 z=re.sub(r'(?i)\b(?:for (?:a term of )?'+N+r' years?|not (?:being |below |public officers\b)|act (?:19|20)\d\d)\b','',z)
 if qualifier.search(z):return False
 return m

def overshoot(t):
 # An 'of whom' breakdown, a term length or nomination clause isn't
 # another total. Only consume it as unmodelled residue, never certify.
 z=rest(t);z=re.sub(r"(?i)\b(not being (?:officers|employees))\b","",z);z=re.sub(r'(?i)\b(?:for a term|for a period|of whom|each of whom|(?:one|two|three|four|five|six|seven) of whom)\b.*','',z)
 z=re.sub(r'(?i)\b(?:one|two|three|four|five|six|seven) $','',z)
 return qualifier.search(z)
