from bind import *
import re

def compact(folder):
 # Dictionary of constant tails, variable lines retained unabridged.
 p=Path(folder);cards=(p/'review.txt').read_text().strip().split('CARD ')[1:];groups={};out=[];index={}
 for c in cards:
  start,finish=c.split('One proposed case: ');j=start.splitlines()[0];end=finish.split('\n');case=end.pop(0);tail='\n'.join(end).strip();require(j in read(p/'receipt.json'))
  if tail not in groups:groups[tail]=chr(65+len(groups));out+=['GROUP '+groups[tail]+' add to each card below with this group code:',tail]
  index[j]=start+'Case: '+case.replace(' (test only [1, 2])','')+' (all slots test only [1, 2]). Group '+groups[tail]
  require(case==re.sub(r'([a-z]+) ([^, ]+)(?=, |\.$)',r'\1 \2 (test only [1, 2])',case.replace(' (test only [1, 2])','')))
 once(p/'short.txt','\n'.join(out)+'\n\n'+'\n\n'.join('CARD '+s for s in index.values())+'\n');print('templates',len(groups),'cards',len(index))
if __name__=='__main__':compact(sys.argv[1])
