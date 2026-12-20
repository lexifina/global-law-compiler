import re,hashlib
sha=lambda s:hashlib.sha256(s.encode()).hexdigest()
lex="theo quy định của|có trách nhiệm|trên địa bàn|đối với|về việc|kể từ ngày|có hiệu lực|quyết định này|có liên quan|trong thời hạn|của ủy ban nhân dân|thực hiện|phê duyệt|thủ tục|nhiệm vụ|nội dung|triển khai|ban hành".split("|")
rx=re.compile(r'\b('+'|'.join(lex)+r') \1\b')
def matches(t,l):
 if l!='vi':return []
 return [(m.start(),m.end(),100 if m[1].count(' ')>1 else 90 if m[1] in lex[:11] else 75) for m in rx.finditer(t) if t[max(0,m.start()-35):m.start()].strip() and t[m.end():m.end()+35].strip()]
