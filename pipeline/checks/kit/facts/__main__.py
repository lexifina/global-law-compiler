"""Stream JSON lines; do not persist input or diagnostics with provision text."""
import sys,json
from . import extract


def run(src=sys.stdin,dst=sys.stdout):
    for line in src:
        if not line.strip():continue
        r=json.loads(line)
        for hit in extract(r['text'],r.get('lang','en'),r.get('doc')):
            print(json.dumps(hit,ensure_ascii=False,separators=(',',':')),file=dst)

if __name__=='__main__':run()
