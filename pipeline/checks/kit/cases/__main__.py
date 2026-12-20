from . import packets
import argparse,json

def main():
    p=argparse.ArgumentParser(description='Blind panel JSONL on stdout. Process panels independently.')
    p.add_argument('wave',type=int,choices=range(1,13));p.add_argument('split',choices=['practice','final']);p.add_argument('panel',choices=['A','B'])
    p.add_argument("--version",default="1.0.1")
    for r in packets(**vars(p.parse_args())):print(json.dumps(r,ensure_ascii=False))
if __name__=='__main__':main()
