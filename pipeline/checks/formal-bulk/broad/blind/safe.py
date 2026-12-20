import sys,re
for i,t in enumerate(open("cards"),1):
 if int(sys.argv[1])<=i<=int(sys.argv[2]):
  if re.search(r"(?i)n[oó]me|nomea|\(fdo|servidora|powył|dni\b|sign[ée]|appoint|nomina|nomm[ée]|^.*\d{9,}",t):print(i,"WITHHOLD");continue
  t=re.sub(r"(?:[A-ZÀ-Þ][.\w’\x27-]*[ ,:-]+){1,}[A-ZÀ-Þ][.\w’\x27-]+", "▢",t);print(t.strip())
