import json,sys
from pathlib import Path
texts=['In this Act, “river” means a thing. “river” means that. “stone” has the meaning given to it.',
 'The clerk shall send notice within 3 days after receiving proof.','The clerk shall send notice within 6 days after receiving proof.',
 'The event is Monday, 31 January 2023 and 31 February 2017. from 2 March 2001 to 7 May 2000',
 '1-10 dog\n11-20 cat\n21-30 bird\n32-40 star',
 '1. Apple entry recorded here;\n2. Bear entry recorded here;\n2. Credit entry recorded here;\n3. End entry recorded here.',
 '10% + 20% = 35%\n61 + 32 = 92',
 'If the number is at least 50 and less than 30. from 5 to 8 days except from 4 to 11 days. 50 (five)',
 'The field (north (left) area) and (south (right) area',
 'See section 11 of this Act.','See section 10 of this Act.','See section 13 of this Act.', 'repealed']
Path('smoke.jsonl').write_text(''.join(json.dumps(dict(level='acts',act_id='test',prov_id=str(j),path=['sec:'+str(j)],seq=j,label_raw=str(j),text=t,language='en'))+'\n' for j,t in enumerate(texts,1)))
