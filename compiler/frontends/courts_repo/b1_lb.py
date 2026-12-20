"""B1 evidence for the Lebanese court decisions held in lebanon-law (folder الأحكام/, 12 courts).

The steps, files and checks of courts_repo/b1.py, pointed at another repository:
  b1_lb.py prepare --out B1DIR --stage STAGE [--repo GITDIR]
  b1_lb.py build|compare|planted --out B1DIR
  b1_lb.py bundle --out B1DIR --stage STAGE --name-root PUBLISHED_DIR
Eligible: every path ending in ".md" under الأحكام/<court folder>/ for the 12 folders of
run.LB_COURTS, in the tree of commit run.LB_COMMIT; id "<court id>/<path below the court folder
without .md>"; sorted by code point; random.Random(seed).sample(eligible, 2000)."""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path[:0] = [ROOT, os.path.join(ROOT, "compiler", "tests"), os.path.join(ROOT, "compiler", "frontends")]
from courts_repo import b1 as B  # noqa: E402
from courts_repo import run as RR  # noqa: E402

STAGE_PUBLISHED = "/data/lint/ast-store/glc-f-courts-repo/b1-lb/stage"  # the sampled blobs of LB_COMMIT, copied
# with the bundle: the held copy /data/lint/corpora/lebanon-law is at an older commit (7478da8b) and lacks some files
FOLDER = {v: k for k, v in RR.LB_COURTS.items()}  # folder below الأحكام/ -> court id


def folder_of(court):
    return RR.LB_PREFIX + RR.LB_COURTS[court]


def court_of(folder):
    return FOLDER.get(folder)


def configure(repo=os.path.expanduser("~/inputs/lebanon-law.git")):
    B.PREFIX = RR.LB_PREFIX
    B.REPO = repo
    B.COMMIT = RR.LB_COMMIT
    B.GITHUB = "lexifina/lebanon-law (same commit)"
    B.ELIGIBLE_WHAT = "for the 12 court folders of run.LB_COURTS"
    B.ID_FORM = "lb-repo-<court>/<rest without .md>"
    B.SCRIPT = "b1_lb.py"
    B.SCOPE = {"الآراء/": "opinions and studies, not decisions; not read",
               "other folders of lebanon-law": "legislation, read by the legislative families"}
    B.folder_of, B.court_of = folder_of, court_of
    B.HELD = B.CB.CORPORA = STAGE_PUBLISHED
    B.CB.COUNT_BASIS = ("not_declared: Lebanese decisions print no provision count; the front matter has "
                        "court, number, decided, source and source_copy only")


if __name__ == "__main__":
    configure()
    B.main()
