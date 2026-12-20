import json,sys
flag=lambda a, b: a == b
def parse(raw):
 # Standalone clause parser, no adjacent eval line or second source.
 fields=raw.split()
 assert len(fields)==11 and fields[:4]==[b'example',b':',b'check',b'1'] and fields[6]==b'=' and fields[8:]==[b':=',b'by',b'decide']
 a,b,v=fields[4],fields[5],fields[7];assert a.isdigit() and b.isdigit() and v in (b'true',b'false')
 return (int(a),int(b)),v==b'true'
def compare(packet):
 (a,b),v=parse(packet)
 return flag(a,b)==v
for l in sys.stdin:
 i,s=json.loads(l)
 try: out='-' if compare(s.splitlines()[1].encode()) else 'S'
 except (IndexError,AssertionError,ValueError): out='?'
 print(i,out)
