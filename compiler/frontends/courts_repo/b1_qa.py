"""B1 evidence for the Qatari court rulings held in qatar-law (folder الأحكام/, 3 courts).

The steps, files and checks of courts_repo/b1.py, pointed at another repository:
  b1_qa.py prepare --out B1DIR --stage STAGE [--repo GITDIR]
  b1_qa.py build|compare|planted --out B1DIR
  b1_qa.py bundle --out B1DIR --stage STAGE --name-root PUBLISHED_DIR
Eligible: every path ending in ".md" under الأحكام/<court folder>/ for the 3 folders of run.QA_COURTS
(circuit, level and year subfolders stay in the key path; QICDRC Arabic files keep ".ar" in the id; الأحكام/README.md
is outside every court folder), in the tree of
commit run.QA_COMMIT; id "<court id>/<path below the court folder without .md>"; sorted by code point;
random.Random(seed).sample(eligible, 2000)."""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path[:0] = [ROOT, os.path.join(ROOT, "compiler", "tests"), os.path.join(ROOT, "compiler", "frontends")]
from courts_repo import b1 as B  # noqa: E402
from courts_repo import run as RR  # noqa: E402

STAGE_PUBLISHED = "/data/lint/ast-store/glc-f-courts-repo/b1-qa2/stage"  # the sampled blobs of QA_COMMIT, copied
# with the bundle (the held copy /data/lint/corpora/qatar-law is a working tree; the bundle names its own copy)
FOLDER = {v[0]: k for k, v in RR.QA_COURTS.items()}  # folder below الأحكام/ -> court id


def folder_of(court):
    return RR.QA_PREFIX + RR.QA_COURTS[court][0]


def court_of(folder):
    return FOLDER.get(folder)


def configure(repo=os.path.expanduser("~/inputs/qatar-law.git")):
    B.PREFIX = RR.QA_PREFIX
    B.REPO = repo
    B.COMMIT = RR.QA_COMMIT
    B.GITHUB = "lexifina/qatar-law (same commit)"
    B.ELIGIBLE_WHAT = "for the 3 court folders of run.QA_COURTS"
    B.ID_FORM = "qa-repo-<court>/<rest without .md>"
    B.SCRIPT = "b1_qa.py"
    B.SCOPE = {"other folders of qatar-law": "legislation, read by the legislative families"}
    B.folder_of, B.court_of = folder_of, court_of
    B.HELD = B.CB.CORPORA = STAGE_PUBLISHED
    B.COUNT_READ = {
        "qa-repo-qicdrc/2020/qic-c-002.ar": "hours of preparation in a costs claim",
        "qa-repo-qicdrc/2022/qic-f-012.ar": "components of an amount of salary",
        "qa-repo-qicdrc/2022/qic-f-025": "provisions of the Civil Code relied on",
        "qa-repo-qicdrc/2023/qic-c-004": "pages in a bundle (costs)",
        "qa-repo-qicdrc/2023/qic-c-004.ar": "pages in a bundle (costs)",
        "qa-repo-qicdrc/2023/qic-f-005": "provisions and authorities shown",
        "qa-repo-qicdrc/2023/qic-f-026.ar": "components of an amount",
        "qa-repo-qicdrc/2023/qic-rt-004": "submissions made in the case",
        "qa-repo-qicdrc/2024/qic-a-010": "the constitution of a regulator under regulations; no number of this decision's parts",
        "qa-repo-qicdrc/2024/qic-c-001.ar": "pages of a pleading",
        "qa-repo-qicdrc/2024/qic-c-004.ar": "a stamp fee amount (riyals)",
        "qa-repo-qicdrc/2024/qic-c-011.ar": "annexes and pages of a statement of claim",
        "qa-repo-qicdrc/2024/qic-c-013.ar": "hours of work in a costs claim",
        "qa-repo-qicdrc/2024/qic-f-016.ar": "pages and paragraphs of a statement of claim",
        "qa-repo-qicdrc/2025/qic-f-020.ar": "a count word in the reasoning about another decision; no number of this decision's parts",
        "qa-repo-qicdrc/2025/qic-f-047.ar": "a count word about hearing time; no number of this decision's parts",
        "qa-repo-qicdrc/2026/qic-f-067.ar": "members of a company board",
        "qa-repo-qicdrc/2026/qic-f-068": "pages of an expert report (68)",
        "qa-repo-qicdrc/2026/qic-f-068.ar": "pages of an expert report (68)"
    }
    B.CB.COUNT_BASIS = ("not_declared: the Qatari rulings print no provision count; the front matter has court, "
                        "circuit, level, case or appeal numbers, dates, subjects, content, source, id (cassation and "
                        "investment) or court, citation, date, source, pdf (QICDRC) only")


if __name__ == "__main__":
    configure()
    B.main()
