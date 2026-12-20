from plant import *
import random
# Conceal balance, kind and ground truth, give full body + independent test schedule.
def design():
 r=random.Random(921947);items=list(deck());r.shuffle(items)
 classes=(families+['definition','shadow'])*2
 tr=[(k,i//10) for i,k in enumerate(classes)];r.shuffle(tr)
 for i,((k,fault),(f,a,h,x)) in enumerate(zip(tr,items),1):yield f'W{i:02}',k,fault,f,pair(a,h,x,k,fault)
if __name__=='__main__':
 Path('whole').mkdir(exist_ok=True)
 for n,k,b,f,a in design():
  Path('whole',n).write_text(n+'\n'+'\n'.join(p['text'] for p in a['pp'])+'\n')
