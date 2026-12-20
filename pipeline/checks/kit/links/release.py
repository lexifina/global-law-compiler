"""Emit manifest to stdout; hash covers public package only, paths relative to links/."""
from . import DATA,TABLES,pairs
from .audit import metrics
import hashlib,json,collections

def digest():
    p=DATA.parent;h=hashlib.sha256()
    for f in sorted([*p.glob('*.py'),p/'README.md',*DATA.glob('*.parquet')]):
        h.update(str(f.relative_to(p)).encode()+b'\0'+hashlib.sha256(f.read_bytes()).digest())
    return h.hexdigest()

def manifest():
    return dict(part='links',version='1.3',commit=None,digest='sha256:'+digest(),
        coverage={t:dict(collections.Counter(r['kind'] for r in pairs(t))) for t in TABLES},
        measured=dict(precision='40/40 each table on narrow retrieval by source excerpts; no legal conclusions',
            family_n_all_matched=metrics(),recall=None,sample='balanced SHA256; see links/README.md and data/review.parquet'),
        limits=['Unknown force, binding, reservations, edition equivalence and most parentage; SG parent acts not exact editions; transcriptions only',
          'Not exhaustive; topic and reference links not authority, implementation or conflict',
          'Some unary power anchors; local citations ES PH JP BR ID MX ZA; ID fine exception and SG revised limits require context; ES decisions, survival checked only for select subparts',
          'No git writes permitted here; a maintainer commits'])

if __name__=='__main__':print(json.dumps(manifest(),indent=2))
