"""FLAG-60115: US Federal Register text-layout notices (synthetic copies shaped like held notices, e.g. FR Doc
93-31089 and 98-8605). The discussion before the amending words is the preamble, not a positional gap; each
numbered direction ('3. The authority citation for part 227 ...') is keyed by the part it names and its printed
number, so joint documents that restart the numbering in each part keep distinct keys; a PART title that wraps
onto the next line stays in the heading."""
from compiler.tests.gazette.test_adapter import bundle, rec, all_pass   # noqa: F401

TOP = ("# Endangered and Threatened Species; Status of a Salmon Run\n\n"
       "[Federal Register Volume 59, Number 2 (Tuesday, January 4, 1994)]\n[Rules and Regulations]\n"
       "[Pages 440-450]\n[FR Doc No: 93-31089]\n\n\n"
       "SUMMARY: NMFS is issuing a final rule to reclassify the run.\n\n"
       "    The discussion of the comments received follows in several paragraphs\nof plain text.\n\n"
       "    Comment 1: One commenter asked for a longer period.\n\n"
       "List of Subjects\n\n50 CFR Part 222\n\n    Endangered and threatened species, Exports.\n\n"
       "    Dated: December 14, 1993.\nNancy Foster,\nDeputy Assistant Administrator.\n\n")
TWO = (TOP + "    For the reasons set forth in the preamble, 50 CFR parts 222 and 227 \nare amended as follows:\n\n"
       "PART 222--ENDANGERED FISH OR WILDLIFE\n\n"
       "    1. The authority citation for part 222 continues to read as \nfollows:\n\n"
       "    Authority: 16 U.S.C. 1531-1543.\n\n\nSec. 222.23  [Amended]\n\n"
       "    2. In Sec. 222.23, paragraph (a) is amended by adding the phrase \n``winter-run'' after ``sockeye''.\n\n"
       "PART 227--THREATENED FISH AND WILDLIFE\n\n"
       "    3. The authority citation for part 227 continues to read as \nfollows:\n\n"
       "    Authority: 16 U.S.C. 1531 et seq.\n\n\nSec. 227.4  [Amended]\n\n"
       "    4. In Sec. 227.4, paragraph (e) is removed and paragraphs (f) \nthrough (h) are redesignated.\n").encode()
JOINT = (TOP + "    For the reasons set forth in the joint preamble, part 4 of chapter \nI is amended as follows:\n\n"
         "PART 4--ORGANIZATION AND FUNCTIONS, AVAILABILITY AND RELEASE OF \nINFORMATION, CONTRACTING OUTREACH PROGRAM\n\n"
         "    1. The authority citation for part 4 continues to read as follows:\n\n"
         "    Authority: 12 U.S.C. 93a.\n\n"
         "    2. In Subpart A, Sec. 4.6 is revised to read as follows:\n\n\n"
         "Sec. 4.6  Frequency of examination.\n\n    (a) General. The OCC examines national banks.\n\n"
         "PART 208--MEMBERSHIP OF STATE BANKING INSTITUTIONS IN THE FEDERAL \nRESERVE SYSTEM (REGULATION H)\n\n"
         "    1. The authority citation for part 208 continues to read as \nfollows:\n\n"
         "    Authority: 12 U.S.C. 24.\n\n"
         "    2. In Subpart A, Sec. 208.26 is revised to read as follows:\n\n\n"
         "Sec. 208.26  Frequency of examination.\n\n    (a) General. The Reserve Banks examine member banks.\n").encode()


def _txt(A, n):
    return A[n["segments"][0][1]:n["segments"][0][2]].decode()


def _tree(A):
    b, [(tid, st)] = bundle([(rec("frtxt", unit="2:us-fr"), A)])
    nodes = b.rows("node")
    prov = [n for n in nodes if n["kind"] == "provision"]
    return b, st, nodes, prov


def test_discussion_is_preamble_not_gap():
    b, st, nodes, prov = _tree(TWO)
    pend = [n.get("ext", {}).get("identity_pending") for n in prov]
    assert "positional_gap" not in pend and "address_collision" not in pend, pend
    assert not any("discussion of the comments" in _txt(TWO, p) for p in prov)
    assert any("discussion of the comments" in _txt(TWO, n) for n in nodes
               if n["kind"] not in ("provision", "work", "expression") and n.get("segments"))
    paths = [n.get("ext", {}).get("path") for n in prov]
    assert ["part:222", "amend:1"] in paths and ["part:227", "amend:3"] in paths, paths
    all_pass(b)


def test_joint_document_restarted_numbers_have_distinct_keys():
    b, st, nodes, prov = _tree(JOINT)
    paths = [n.get("ext", {}).get("path") for n in prov]
    assert ["part:4", "amend:1"] in paths and ["part:208", "amend:1"] in paths, paths
    keys = [n.get("provision_key") for n in prov]
    assert len(keys) == len(set(keys))
    assert "address_collision" not in [n.get("ext", {}).get("identity_pending") for n in prov]
    heads = [_txt(JOINT, n) for n in nodes if n["kind"] == "heading"]
    assert any(h.startswith("PART 4--") and "CONTRACTING OUTREACH PROGRAM" in h for h in heads), heads
    all_pass(b)
