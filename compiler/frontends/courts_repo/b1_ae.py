"""B1 evidence for the judgments of the UAE Federal Supreme Court held in united-arab-emirates-law (folder الأحكام/, 1 court).

The steps, files and checks of courts_repo/b1.py, pointed at another repository:
  b1_ae.py prepare --out B1DIR --stage STAGE [--repo GITDIR]
  b1_ae.py build|compare|planted --out B1DIR
  b1_ae.py bundle --out B1DIR --stage STAGE --name-root PUBLISHED_DIR
Eligible: every path ending in ".md" under الأحكام/<court folder>/ for the folder of run.AE_COURTS
(the chamber subfolders, e.g. الدائرة-المدنية/, stay in the key path), in the tree of
commit run.AE_COMMIT; id "<court id>/<path below the court folder without .md>"; sorted by code point;
all 640 (fewer than 2000)."""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path[:0] = [ROOT, os.path.join(ROOT, "compiler", "tests"), os.path.join(ROOT, "compiler", "frontends")]
from courts_repo import b1 as B  # noqa: E402
from courts_repo import run as RR  # noqa: E402

STAGE_PUBLISHED = "/data/lint/ast-store/glc-f-courts-repo/b1-ae2/stage"  # the sampled blobs of AE_COMMIT, copied
# with the bundle (the held copy /data/lint/corpora/united-arab-emirates-law is a working tree; the bundle names its own copy)
FOLDER = {v: k for k, v in RR.AE_COURTS.items()}  # folder below الأحكام/ -> court id


def folder_of(court):
    return RR.AE_PREFIX + RR.AE_COURTS[court]


def court_of(folder):
    return FOLDER.get(folder)


def configure(repo=os.path.expanduser("~/inputs/united-arab-emirates-law.git")):
    B.PREFIX = RR.AE_PREFIX
    B.REPO = repo
    B.COMMIT = RR.AE_COMMIT
    B.GITHUB = "lexifina/united-arab-emirates-law (same commit)"
    B.ELIGIBLE_WHAT = "for the court folder of run.AE_COURTS"
    B.ID_FORM = "ae-repo-<court>/<rest without .md>"
    B.SCRIPT = "b1_ae.py"
    B.SCOPE = {"other folders of united-arab-emirates-law": "legislation, read by the legislative families"}
    B.folder_of, B.court_of = folder_of, court_of
    B.HELD = B.CB.CORPORA = STAGE_PUBLISHED
    B.CB.COUNT_BASIS = ("not_declared: the UAE judgments print no provision count; the front matter has court, "
                        "case, session_day, section, volume, volume_serial, volume_page, source and "
                        "archive_capture only")


if __name__ == "__main__":
    configure()
    B.main()
