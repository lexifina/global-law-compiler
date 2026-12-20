# Hide residual uppercase words in diagnostic view. Keep short structural tokens.
import sys,re
for s in sys.stdin:
 print(re.sub(r'\b[^\W\d_]{3,}\b',lambda m:'□' if m[0][0].isupper() else m[0],s),end='')
