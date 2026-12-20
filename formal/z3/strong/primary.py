from run1 import *
import concurrent.futures
if __name__=='__main__':
 xs=[x for x in jobs() if x['part']=='national' and x['cc'] not in accepted and x['path']!='index/ke']
 print('national-1',len(xs),flush=True)
 with concurrent.futures.ProcessPoolExecutor(6) as pool:
  list(pool.map(run,xs))
