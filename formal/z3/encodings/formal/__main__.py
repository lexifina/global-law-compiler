import argparse,json,sys
from pathlib import Path
from . import bridge,lock,solve,proof_lock,prove,loads


def main():
    p=argparse.ArgumentParser(description="Lock before solving; archive stdout including review/unknown.")
    p.add_argument("action",choices=("bridge","lock","solve","proof-lock","prove"))
    p.add_argument("file",help="JSON file or -")
    p.add_argument("--pin",help="independently archived receipt sha256")
    p.add_argument("--candidate",help="file with an alternative Lean test (JSON)")
    a=p.parse_args()
    if a.pin is not None and a.action not in ('solve','prove'): p.error('--pin only for solve/prove')
    if a.candidate is not None and a.action!='prove': p.error('--candidate only for prove')
    data=loads(sys.stdin.read() if a.file=="-" else Path(a.file).read_text())
    match a.action:
        case "bridge": ans=bridge(data)
        case "lock": ans=lock(data)
        case "proof-lock": ans=proof_lock(data)
        case "solve": ans=solve(data,pin=a.pin)
        case "prove": ans=prove(data,loads(Path(a.candidate).read_text()) if a.candidate else None,pin=a.pin)
    print(json.dumps(ans,ensure_ascii=False))
    return 0 if ans.get("status","locked") in ("hit","clear","proved","locked") else 2


if __name__=="__main__":
    sys.exit(main())
