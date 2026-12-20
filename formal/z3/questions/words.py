"""Plain statements for independent review without answers."""
from catalogue import T
verbs={
'dup':'Does any number occur twice in this list (including non-neighbours): {x}?',
'skip':'Reading {x} in order, is any next number more than one above its predecessor?',
'repeat':'In the phrase «{x}», are two neighbouring words letter-for-letter identical?',
'omit':'Can one remove exactly one word from «{y}» and get «{x}», without changing the other words?',
'balance':'Do these literal parentheses fail to pair in order: {x}?',
'absent':'Is {x} missing from this closed list: {y}?',
'ne':'Does the value {x} differ from the other value {y}?',
'date':'Taking {x} in year-month-day order under today’s usual leap year rules, is this an impossible date?',
'weekday':'Is the weekday of {x} different from day {y} counting Monday as zero?',
'length':'Does the year text {x} contain other than four digits?',
'sum':'Does {x} differ from the sum of {y}?',
'gt':'Is {x} greater than {y}?','floor':'Is the local value {x} smaller than the required {y}?',
'limit':'Is the local value {x} larger than the limit {y}?','capacity':'Are the {x} claims more than the {y} interchangeable slots?',
'product':'Reading these as opening balance, multiplier top and bottom, number of periods and closing balance: {x}. Does exact repeated multiplication give a different balance?',
'gap':'Is any whole number from {x} inclusive missed by all of these inclusive ranges: {ranges}?',
'empty':'Is there no whole number common to all these inclusive ranges: {ranges}?',
'overlap':'Can the same whole number fit two of these inclusive ranges: {ranges}?',
'sat':'Take {clauses}. Each group needs at least one choice, a minus sign means the opposite. Is that impossible?',
'diff':'Can no timetable meet these limits (first time less second time at most third number in each group): {triples}?',
'outside':'Is the day numbered {x} outside the days {y} inclusive?',
'reach':'Is there no path between {x} in that order, following the links {ranges}?',
'clash':'For the very same event, are “{x}” and “{y}” opposite commands?',
'sets':'Do the two full lists {x} and {y} differ in membership?',
'subset':'Is any required member of {y} missing from {x}?',
'defeat':'Each pair gives rank then direction, highest rank wins. Is there still a tie between opposites among {ranges}?',
'cycle':'Can one follow links in {ranges} back to the starting point by at least one step?',
'fixed':'Read {x} as successive yes or no rules numbered from one. Copy the listed rule or reverse it if marked minus; T and F are fixed yes and no. Is there other than one simultaneous solution?',
'neither':'One is yes and zero no. Are {x} and {y} both no?',
'both':'One is yes and zero no. Are {x} and {y} both yes?',
'short':'Is the body empty given {x} nonblank characters?'}

def plain(k,rows):
 op=T[k]['op'];a=rows[0];b=rows[1] if len(rows)>1 else [];z=b if op in ('gap','reach') else a
 def by(n):return ', '.join(' to '.join(z[i:i+n]) if n==2 else '('+' '.join(z[i:i+n])+')' for i in range(0,len(z),n))
 x=' '.join(a);y=' '.join(b)
 if op in ('gap','reach'):x=' to '.join(a)
 if op=='outside':y=' to '.join(b)
 return verbs[op].format(x=x,y=y,ranges=by(2),triples=by(3),clauses='; '.join(' '.join(r) for r in rows))

def literally(k,r):
 s=plain(k,r)
 if k=='locator':s='Only the article or section numbers, not which law is meant. '+s
 if k=='figures':s='Read words first, digits second. '+s
 if k=='bands':s='Population. Take “mais de” as strictly above, bare “de” as including the stated number and “até” as including it. Ignore the council seat count. '+s
 if k=='omission':s='First and second excerpts in the order shown. '+s
 return s
