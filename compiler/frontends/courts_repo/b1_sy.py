"""B1 evidence for the Syrian court decisions held in syria-law (folder الأحكام/, 2 courts).

The steps, files and checks of courts_repo/b1.py, pointed at another repository:
  b1_sy.py prepare --out B1DIR --stage STAGE [--repo GITDIR]
  b1_sy.py build|compare|planted --out B1DIR
  b1_sy.py bundle --out B1DIR --stage STAGE --name-root PUBLISHED_DIR
Eligible: every path ending in ".md" under الأحكام/<court folder>/ for the 2 folders of run.SY_COURTS
(the general assembly subfolder محكمة-النقض/الهيئة-العامة/ stays in the cassation key path), in the tree of
commit run.SY_COMMIT; id "<court id>/<path below the court folder without .md>"; sorted by code point;
random.Random(seed).sample(eligible, 2000)."""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path[:0] = [ROOT, os.path.join(ROOT, "compiler", "tests"), os.path.join(ROOT, "compiler", "frontends")]
from courts_repo import b1 as B  # noqa: E402
from courts_repo import run as RR  # noqa: E402

STAGE_PUBLISHED = "/data/lint/ast-store/glc-f-courts-repo/b1-sy/stage"  # the sampled blobs of SY_COMMIT, copied
# with the bundle (the held copy /data/lint/corpora/syria-law is a working tree; the bundle names its own copy)
FOLDER = {v: k for k, v in RR.SY_COURTS.items()}  # folder below الأحكام/ -> court id


def folder_of(court):
    return RR.SY_PREFIX + RR.SY_COURTS[court]


def court_of(folder):
    return FOLDER.get(folder)


def configure(repo=os.path.expanduser("~/inputs/syria-law.git")):
    B.PREFIX = RR.SY_PREFIX
    B.REPO = repo
    B.COMMIT = RR.SY_COMMIT
    B.GITHUB = "lexifina/syria-law (same commit)"
    B.ELIGIBLE_WHAT = "for the 2 court folders of run.SY_COURTS"
    B.ID_FORM = "sy-repo-<court>/<rest without .md>"
    B.SCRIPT = "b1_sy.py"
    B.SCOPE = {"other folders of syria-law": "legislation (constitution, laws and decrees), read by the legislative "
                                             "families"}
    B.folder_of, B.court_of = folder_of, court_of
    B.HELD = B.CB.CORPORA = STAGE_PUBLISHED
    B.CB.COUNT_BASIS = ("not_declared: the Syrian files are headnote extracts and print no provision count; the "
                        "front matter has court, decision_number, case_number, decision_date, citation, "
                        "source_copy and source_copy_status only")


if __name__ == "__main__":
    configure()
    B.main()
