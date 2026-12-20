"""Build decision trees for court collections held inside country repositories (actfile layout).

A thin reader over courts2: the tree builder, shard layout, per-tree checks and stats are courts2's
(run.build_shard, run.bundle, run.verdict, common.emit); this module adds the collections, their
held-copy records (licence, retrieval, terms) and the section rules (rules_in for India).
Input rows: {decision_id: <path below the court folder without .md>, court_id, _path, _file, front
matter fields}. The decision key is the whole path below the court folder because the same file
name repeats across benches and dates (22,058 pairs in courts/high-courts at 634376e7)."""
import hashlib, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path[:0] = [ROOT, os.path.join(ROOT, "compiler", "tests"), os.path.join(ROOT, "compiler", "frontends")]
from courts2 import run as CR, common  # noqa: E402
from courts_repo import rules_in, rules_lb, rules_sy, rules_ae, rules_qa, rules_cn  # noqa: E402
from courts_repo import extra, rules_cellar  # noqa: E402
from courts2 import citepat  # noqa: E402

IMPL = "compiler/frontends/courts_repo"
IN_COMMIT = "634376e79a7a72e567ef7eac3152f3ec6bca798e"  # india-law, held copy and lexifina GitHub repository
IN_LICENSE_SHA = "7aaae0e62eef42fafdf641df1c20c69b814f55f5a354d8f8366c904ac1937463"
IN_HC = ("allahabad", "andhra-pradesh", "bombay", "calcutta", "chhattisgarh", "delhi", "gauhati", "gujarat",
         "himachal-pradesh", "jammu-and-kashmir-and-ladakh", "jharkhand", "karnataka", "kerala", "madhya-pradesh",
         "madras", "manipur", "meghalaya", "orissa", "patna", "punjab-and-haryana", "rajasthan", "sikkim",
         "telangana", "tripura", "uttarakhand")
IN_TERMS = dict(terms_ref={"where": "india-law LICENSE and README.md (High Court and Supreme Court judgments: "
                                    "Dattam Labs open data, CC BY 4.0) @634376e7", "read": "2026-12-16",
                           "sha256": IN_LICENSE_SHA},
                rights={"hold": "yes", "process_internal": "yes", "show_explorer": "unknown",
                        "release_outside": "unknown"})
COURTS = {"in-hc-" + c: dict(rules=rules_in, holding="corpora/india-law", authority="third_party",
                             licence="CC-BY-4.0 (Dattam Labs)", commit=IN_COMMIT, folder="courts/high-courts/" + c,
                             terms=IN_TERMS, types=rules_in.decision_type, portal="https://judgments.ecourts.gov.in/")
          for c in IN_HC}
LB_COMMIT = "796ab5bd75b310410e42cc0b77f81c10720422cd"  # lebanon-law, lexifina GitHub repository
LB_LICENSE_SHA = "0d36d7913c1322969f168b053d81f25e52ed7a44c4dd5f8968858e9718e5c255"
LB_PREFIX = "الأحكام/"
# court id -> folder below الأحكام/ (each folder is one court; the press cassation folder is its own court)
LB_COURTS = {"lb-repo-constitutional-council": "المجلس-الدستوري", "lb-repo-judicial-council": "المجلس-العدلي",
             "lb-repo-civil-first-instance": "المحاكم-الابتدائية-المدنية",
             "lb-repo-labour-arbitration": "مجالس-العمل-التحكيمية", "lb-repo-state-council": "مجلس-شورى-الدولة",
             "lb-repo-criminal-appeal": "محاكم-الاستئناف-الجزائية", "lb-repo-civil-appeal": "محاكم-الاستئناف-المدنية",
             "lb-repo-criminal-court": "محاكم-الجنايات", "lb-repo-press-appeal": "محكمة-استئناف-المطبوعات",
             "lb-repo-press-cassation": "محكمة-التمييز-الجزائية-المطبوعات",
             "lb-repo-criminal-cassation": "محكمة-التمييز-الجزائية", "lb-repo-civil-cassation": "محكمة-التمييز-المدنية"}
LB_TERMS = dict(terms_ref={"where": "lebanon-law LICENSE (decisions: Centre for Research and Studies in Legal "
                                    "Informatics, Lebanese University, no licence stated, reproduced with "
                                    "attribution; Constitutional Council texts from cc.gov.lb, no licence stated) "
                                    "@796ab5bd", "read": "2026-12-16", "sha256": LB_LICENSE_SHA},
                rights={"hold": "yes", "process_internal": "yes", "show_explorer": "unknown",
                        "release_outside": "unknown"})
COURTS.update({c: dict(rules=rules_lb, holding="corpora/lebanon-law", authority="third_party",
                       licence="none stated (attribution: Centre for Research and Studies in Legal Informatics, "
                               "Lebanese University)", commit=LB_COMMIT, folder=LB_PREFIX + f, terms=LB_TERMS,
                       types=rules_lb.decision_type, portal=None)
               for c, f in LB_COURTS.items()})

SY_COMMIT = "e78c17e8320a0667f9db56c40ab084b08f086f7a"  # syria-law, lexifina GitHub repository (held copy same commit)
SY_LICENSE_SHA = "5ecfe9c494f42e27275edcc7e40d4f30c4c86a62f32ee19909af8e48c45442f6"
SY_PREFIX = "الأحكام/"
# court id -> folder below الأحكام/ (the general assembly subfolder الهيئة-العامة/ stays in the key path)
SY_COURTS = {"sy-repo-cassation": "محكمة-النقض", "sy-repo-supreme-administrative": "المحكمة-الإدارية-العليا"}
SY_TERMS = dict(terms_ref={"where": "syria-law LICENSE (no licence stated for the decisions; repository "
                                    "contributions CC0) and README.md (decisions: secondary copies from mohamah.net, "
                                    "verification against the official text pending) @e78c17e8", "read": "2026-12-16",
                           "sha256": SY_LICENSE_SHA},
                rights={"hold": "yes", "process_internal": "yes", "show_explorer": "unknown",
                        "release_outside": "unknown"})
COURTS.update({c: dict(rules=rules_sy, holding="corpora/syria-law", authority="third_party",
                       licence="none stated (secondary copy, mohamah.net)", commit=SY_COMMIT, folder=SY_PREFIX + f,
                       terms=SY_TERMS, types=rules_sy.decision_type, portal=None, date_field="decision_date")
               for c, f in SY_COURTS.items()})

AE_COMMIT = "31a24cf3178f893c09690a7609df985b65faf3d6"  # united-arab-emirates-law, lexifina GitHub repository
AE_LICENSE_SHA = "f5a140428eac7b34785898ab1a9281f3e5c34a497d4f4fe304d14538393d6abf"
AE_PREFIX = "الأحكام/"
# court id -> folder below الأحكام/ (the chamber subfolder, e.g. الدائرة-المدنية/, stays in the key path)
AE_COURTS = {"ae-repo-federal-supreme": "المحكمة-الاتحادية-العليا"}
AE_TERMS = dict(terms_ref={"where": "united-arab-emirates-law LICENSE (judgments: no copyright protection under "
                                    "Federal Decree-Law 38/2021 Art. 3(2); repository contributions CC0) and "
                                    "STRUCTURE.md (judgments from the Technical Office yearly volumes) @31a24cf3",
                           "read": "2026-12-16", "sha256": AE_LICENSE_SHA},
                rights={"hold": "yes", "process_internal": "yes", "show_explorer": "unknown",
                        "release_outside": "unknown"})
COURTS.update({c: dict(rules=rules_ae, holding="corpora/united-arab-emirates-law", authority="third_party",
                       licence="none stated; official judgments excluded from copyright (Federal Decree-Law "
                               "38/2021 Art. 3(2))", commit=AE_COMMIT, folder=AE_PREFIX + f,
                       terms=AE_TERMS, types=rules_ae.decision_type, portal=None, date_field="session_day")
               for c, f in AE_COURTS.items()})

QA_COMMIT = "7124657ed94db56c6f223016b6373f078c8745ec"  # qatar-law, lexifina GitHub repository
QA_LICENSE_SHA = "eeb807604dbe30ab65168820f81b2689ded503c03e7e9d6a660a632b46f14bf5"
QA_PREFIX = "الأحكام/"
# court id -> (folder below الأحكام/, date field); circuit, level and year subfolders stay in the key path
QA_COURTS = {"qa-repo-cassation": ("محكمة-التمييز", "ruling_date"),
             "qa-repo-investment-trade": ("محكمة-الاستثمار-والتجارة", "ruling_date"),
             "qa-repo-qicdrc": ("محكمة-قطر-الدولية", "date")}
QA_TERMS = dict(terms_ref={"where": "qatar-law LICENSE (court rulings: official documents excluded from copyright, "
                                    "Law No. 7 of 2002; repository contributions CC0) @7124657e",
                           "read": "2026-12-16", "sha256": QA_LICENSE_SHA},
                rights={"hold": "yes", "process_internal": "yes", "show_explorer": "unknown",
                        "release_outside": "unknown"})
COURTS.update({c: dict(rules=rules_qa, holding="corpora/qatar-law", authority="third_party",
                       licence="none stated; official court rulings excluded from copyright (Law No. 7 of 2002)",
                       commit=QA_COMMIT, folder=QA_PREFIX + f, terms=QA_TERMS, types=rules_qa.decision_type,
                       portal=None, date_field=df)
               for c, (f, df) in QA_COURTS.items()})


CN_COMMIT = "8cfb75cfc5f3fb8a27e225d57c8d5203f5c9c90f"
CN_LICENSE_SHA = "efc8e1c3e8ed6a1e9726777bb8f6d1c7b26847ac186d35ab4cad3031cbe1b67a"
CN_PREFIX = "案例/"
CN_COURTS = {"cn-repo-spc-gazette": "最高人民法院公报", "cn-repo-spc-guiding": "指导性案例"}
CN_TERMS = dict(terms_ref={"where": "china-law LICENSE @8cfb75cf (repository structuring CC0; judicial "
                                    "documents: PRC Copyright Law art. 5)", "read": "2026-12-16",
                           "sha256": CN_LICENSE_SHA},
                rights={"hold": "yes", "process_internal": "yes", "show_explorer": "unknown",
                        "release_outside": "unknown"})
COURTS.update({c: dict(rules=rules_cn, holding="corpora/china-law", authority="third_party",
                       licence="judicial documents excluded (art. 5); repository structure CC0",
                       commit=CN_COMMIT, folder=CN_PREFIX + f, terms=CN_TERMS, types=rules_cn.decision_type,
                       portal=None, date_field="decided" if c.endswith("gazette") else None)
               for c, f in CN_COURTS.items()})


COURTS.update({c: dict(rules=rules_cellar, holding=rules_cellar.HOLDING, authority='official_copy')
               for c in rules_cellar.COURTS.values()})


def implementation_digest():
    """SHA-256 over this front end's sources and the courts2 sources it runs (sorted names)."""
    h = hashlib.sha256()
    for d in (HERE, os.path.join(ROOT, "compiler", "frontends", "courts2")):
        for fn in sorted(f for f in os.listdir(d) if f.endswith(".py")):
            with open(os.path.join(d, fn), "rb") as f:
                h.update(os.path.basename(d).encode() + b"/" + fn.encode() + b"\0" + hashlib.sha256(f.read()).digest())
    return h.hexdigest()


def _retrieved_from(c, r):
    """The portal file (India); else the front matter source address when it is a URL, else its url field."""
    pf = r.get("portal_file")
    if c["portal"]:
        return (c["portal"] + pf) if pf else None
    if c["rules"] is rules_cn and (r.get("original") or "").startswith(("http://", "https://")):
        return r["original"]
    for k in ("source", "url", "source_copy"):
        v = r.get(k) or ""
        if k == "source_copy" and v.startswith("[") and v.endswith("]"):  # a list field: its first address
            v = v[1:-1].split(",")[0].strip().strip('"')
        if v.startswith(("http://", "https://")):
            return v
    return None


def record(court, r):
    if court in rules_cellar.COURTS.values():
        return rules_cellar.record(court, r)
    c = COURTS[court]
    if "_file" in r:
        with open(r["_file"], "rb") as f:
            src = f.read()
    else:  # synthetic fixture (tests)
        src = r["_text"].encode("utf-8")
    rec = dict(court_id=court, key=r["decision_id"], path=r["_path"], holding=c["holding"], licence=c["licence"],
               authority=c["authority"], media_type="text/markdown",
               retrieved_from=_retrieved_from(c, r), decision_type=c["types"](src),
               date=r.get(c.get("date_field", "decided")) or None, sha256=None, commit=c["commit"],
               retrieval_basis="repository commit " + c["commit"])
    rec.update(c["terms"])
    if court in CN_COURTS:
        fields = ("issued", "status", "source", "original", "withdrawn", "withdrawn_by", "withdrawn_source")
        rec["report"] = {k: r[k] for k in fields if r.get(k)}
    if r.get("duplicate_of"):  # set by overlap.annotate; the tree and its keys do not depend on it
        rec["duplicate_of"] = r["duplicate_of"]
    return rec


def install():
    """Point courts2's runner at these collections (its build_shard and main read module globals)."""
    CR.COURTS.update(COURTS)
    citepat.PATTERNS.update({c: extra.PATTERNS for c in COURTS if c.startswith("in-hc-")})
    citepat.PATTERNS.update({c: extra.PATTERNS_LB for c in COURTS if c.startswith(("lb-repo-", "sy-repo-", "ae-repo-", "qa-repo-"))})
    citepat.PATTERNS.update({c: extra.PATTERNS_LB + (("leg", extra.LB_PENAL),)
                             for c in COURTS if c.startswith("lb-repo-")})
    if not hasattr(common.emit, "wrapped"):
        common.emit = extra.wrap(common.emit)
    CR.record = record
    CR.implementation_digest = implementation_digest
    common.IMPL = IMPL


if __name__ == "__main__":
    install()
    CR.main()
