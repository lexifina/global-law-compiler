"""B1.4 counting causes (pdffam-labels@8): each test is one pattern seen in held documents of the B2 sample."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT)
from compiler.frontends.pdffam import adapter
from compiler.frontends.pdffam.labels import numbered, numbered_run_list
from pdffam.test_gate import _build, _labels


def _lines(text):
    return [t for _, _, t in adapter.split_fused(adapter.lines_of(text.encode()))]


def test_fused_first_section_with_words_is_split():
    ls = _lines("the Governor is pleased to make and promulgate the following\n"
                "Ordinance:1. (1) This Ordinance may be called the Example Ordinance.\n")
    assert ls[-2] == "Ordinance:"
    assert ls[-1].startswith("1. (1) This Ordinance")


def test_colon_list_inside_a_section_stays_whole():
    ls = _lines("the following persons shall be members:1. the Chairman\n")
    assert ls == ["the following persons shall be members:1. the Chairman"]


def test_fused_heading_number_without_space():
    assert numbered("25.Statutes.\u2014The Senate may make statutes") == ("25.", 25)
    assert numbered("25.Statutes.--The Senate") == ("25.", 25)
    assert numbered("25.5 per cent") is None
    assert numbered("1.The rate is five") is None          # no closing dash: not a heading


def test_lone_note_marker_does_not_break_a_run():
    runs = numbered_run_list([(1, 1), (5, 2), (9, 3), (12, 1), (20, 4)])
    assert [n for _, n in runs[0]] == [1, 2, 3, 4]
    assert len(runs) == 1


def test_genuine_restart_at_one_still_opens_a_new_run():
    runs = numbered_run_list([(1, 1), (5, 2), (9, 1), (14, 2)])
    assert [[n for _, n in r] for r in runs] == [[1, 2], [1, 2]]


TOC_DOC = """THE EXAMPLE ORDINANCE, 1959
CONTENTS
SECTIONS.
1.
Short title and extent.
2.
Application.
3.
Devolution.
4.
Repeal and savings.
AN
ORDINANCE
to consolidate the law governing an example matter in the Province.
WHEREAS, it is expedient to consolidate the law governing an example matter.
NOW, THEREFORE, the Governor is pleased to make and promulgate the following
Ordinance:1. (1) This Ordinance may be called the Example Ordinance, 1959.
(2) It extends to the whole of the Province.
2.
Notwithstanding any rule or custom to the contrary, the provisions of
section 3 shall apply where a person dies intestate.
3. (1) When a person governed by the old law dies intestate leaving any land,
the widow shall be entitled to the same interest in the land.
1.
In sub-section (2), for the words "Province" the words "Region" were substituted.
(2) Any interest devolving under this section shall be a limited interest.
4. (1) The following enactments are hereby repealed.
(2) Nothing in this section affects anything done before.
"""


def test_contents_then_body_with_note_marker():
    root, st = _build(TOC_DOC)
    assert _labels(root, "provision") == ["1.", "2.", "3.", "4."]


SCHED_DOC = """THE EXAMPLE UNIVERSITY ORDINANCE
1. Short title.\u2014This Ordinance may be called the Example Ordinance.
The Ordinance comes into force at once on publication in the Gazette.
2. Definitions.\u2014In this Ordinance, unless there is anything repugnant
in the subject or context, the following words have these meanings.
3. Incorporation.\u2014The University shall be a body corporate by its name.
It shall have perpetual succession and a common seal for its acts.
STATUTES, REGULATIONS AND RULES
4.Statutes.\u2014Subject to this Ordinance, the Senate may make statutes
for the University and for any of its colleges, from time to time.
5. Regulations.\u2014The Syndicate may make regulations for the University.
The regulations shall be published in the Gazette when they are made.
"""


def test_fused_heading_numbers_in_body():
    root, st = _build(SCHED_DOC)
    assert _labels(root, "provision") == ["1.", "2.", "3.", "4.", "5."]


def test_omission_mark_is_not_a_leader():
    assert numbered("4. Power to make rules.\u2014 1[\u2026\u2026\u2026]the Power to make rules") == ("4.", 4)
    assert numbered("4. Short title ........ 12") is None


CONTENTS_ONE_DOC = """THE EXAMPLE ACT, 1960
CONTENTS
1.
Short title.
2.
Definitions.
3.
Repeal.
AN
ACT
to provide for an example matter.
It is hereby enacted as follows:
1. Short title.\u2014This Act may be called the Example Act, 1960.
It extends to the whole of the Province at once.
2. Definitions.\u2014In this Act, unless the context otherwise requires,
the words used have the meanings given here.
3. Repeal.\u2014The Example Ordinance is hereby repealed in full.
Nothing in this section affects anything done before.
"""


def test_contents_followed_at_once_by_first_section():
    root, st = _build(CONTENTS_ONE_DOC)
    assert _labels(root, "provision") == ["1.", "2.", "3."]


def test_contents_lower_case_sections_heading():
    root, st = _build(CONTENTS_ONE_DOC.replace("CONTENTS\n", "CONTENTS\nSections.\n"))
    assert _labels(root, "provision") == ["1.", "2.", "3."]


def test_wrapped_enacting_lead_is_not_an_enumeration():
    doc = CONTENTS_ONE_DOC.replace("It is hereby enacted as follows:\n",
                                   "It is hereby enacted by the Provincial Assembly as\nfollows:\n")
    root, st = _build(doc)
    assert _labels(root, "provision") == ["1.", "2.", "3."]
