"""EXP-30233: partial (split) commencement in East Asian supplementary provisions.

Literature: Palmirani, Governatori, Rotolo, Sartor and others model a commencement clause
with exceptions as several force events, each scoped to parts (temporal defeasible logic;
Akoma Ntoso lifecycle/eventRef with a period per part, LegalDocML OASIS 2018). A version
record with one valid_from for such an act overstates force for the excepted parts.

Measured on the held corpora (lexifina repositories, shallow clones, 16 Dec 2026):
- KO 부칙 commencement articles: 13,864 of 93,877 split (14.8%) under KO_SPLIT; seeded
  audit of 30 hits (seed 30233): 30 true; 4,508 split acts have one in-force row only.
- TW last article: 90 of 992 split under TW_SPLIT; audit 30/30 true.
- ZH (PRC 法律 + 行政法规): 0 of 969 split: the pattern is near-absent there.
Sentences below are from held files (path given). FLAG-30135 tracks the missing marking.
"""
import importlib
import re

import pytest

KO_SPLIT = re.compile(r"시행한다\.\s*(?:다만|단)[,ㆍ\s][^.]{0,300}?(?:규정|부분|조|항|호|사항)"
                      r"[^.]{0,200}?시행(?:한다|하고|하며)")
# applicability from another date is not force (Governatori et al. 2007: force vs. application)
KO_APPLY = re.compile(r"시행한다\.\s*(?:다만|단)[,ㆍ\s][^.]{0,300}?(?:규정|부분|조|항|호)[^.]{0,200}?적용한다")
KO_DECREE = re.compile(r"시행일은\s*대통령령으로\s*정한다|대통령령으로\s*정하는\s*날부터\s*시행")
TW_SPLIT = [
    re.compile(r"施行[。；]\s*但[^。]{0,300}?條[^。]{0,200}?(?:施行|定之)"),
    re.compile(r"除[^。]{0,400}?條[^。]{0,200}?外[，,]\s*自[^。]{0,40}施行"),
]


def ko_split(text):
    return bool(KO_SPLIT.search(text))


def tw_split(text):
    return any(rx.search(text) for rx in TW_SPLIT)


KO_POSITIVE = [
    # 법률/1995/국민건강증진법/buchik-20171230-15339.md
    "제1조(시행일) 이 법은 공포한 날부터 시행한다. 다만, 제9조제4항제24호의 개정규정은 공포 후 6개월이 "
    "경과한 날부터, 제9조제6항의 개정규정은 공포 후 1년이 경과한 날부터 각각 시행한다.",
    # 법률/2018/금융혁신지원 특별법/buchik-20210420-18117.md
    "제1조(시행일) 이 법은 공포 후 3개월이 경과한 날부터 시행한다. 다만, 별표의 개정규정은 공포한 날부터 시행한다.",
    # 법률/2018/제2연평해전 전사자 보상에 관한 특별법/buchik-20230304-19228.md (cross-amendment exception)
    "제1조(시행일) 이 법은 공포 후 3개월이 경과한 날부터 시행한다. 다만, 부칙 제7조에 따라 개정되는 법률 중 "
    "이 법 시행 전에 공포되었으나 시행일이 도래하지 아니한 법률을 개정한 부분은 각각 해당 법률의 시행일부터 시행한다.",
    # 대통령령/2000/화장품법시행령/buchik-20190312-29621.md
    "이 영은 2019년 3월 14일부터 시행한다. 다만, 제2조제3호, 제14조제1호의2 및 제15조제1호의2의 개정규정과 "
    "제14조제1호의3ㆍ제2호, 별표 1 및 별표 2의 개정규정 중 맞춤형화장품판매업과 관련된 부분은 2020년 3월 14일부터 시행한다.",
    # the "단," variant (KO2): same split, older drafting
    "이 법은 공포한 날부터 시행한다. 단, 제5조의 규정은 1990년 1월 1일부터 시행한다.",
]
KO_NEGATIVE = [
    "이 법은 공포한 날부터 시행한다.",
    "제1조(시행일) 이 법은 공포 후 6개월이 경과한 날부터 시행한다.",
]
TW_POSITIVE = [
    # law/1999/D0060066/article/40.md
    "本條例自公布日施行。但中華民國一百年十二月三十日修正公布之第二十四條之一、第二十四條之二及第二十九條第一項第二款、"
    "一百零九年十二月三十日修正之條文施行日期，由行政院定之。",
    # law/1948/H0040001/article/49.md
    "本法除中華民國一百零三年六月十八日修正公布之第四十四條自一百零三年八月一日施行外，自公布日施行。",
    # law/1929/M0050001/article/71.md
    "本法自公布日施行。但中華民國一百零五年七月五日修正之第七條之一、第三十九條及第六十八條條文，自公布後六個月施行。",
]
ZH_NEGATIVE = [
    # china-law/法律/船舶吨税法/第022条.md
    "本法自2018年7月1日起施行。2011年12月5日国务院公布的《中华人民共和国船舶吨税暂行条例》同时废止。",
    "本法自2012年1月1日起施行。",
    "本法自公布日施行。",
]
KO_APPLY_ONLY = [
    # applicability of an amended rule from a later date: not a second force date
    "이 법은 공포한 날부터 시행한다. 다만, 제3조의 개정규정은 2020년 1월 1일 이후 최초로 신고하는 분부터 적용한다.",
]
DECREE_DATED = [
    "제1조(시행일) 이 법의 시행일은 대통령령으로 정한다.",
    # TW: date delegated to the Executive Yuan; a delegation, not a stated split
    "本法施行日期，由行政院定之。但行政院得分別情形定其一部或全部之施行日期。",
]


@pytest.mark.parametrize("text", KO_POSITIVE)
def test_ko_split_found(text):
    assert ko_split(text)


@pytest.mark.parametrize("text", KO_NEGATIVE + KO_APPLY_ONLY)
def test_ko_single_or_applicability_not_split(text):
    assert not ko_split(text)


@pytest.mark.parametrize("text", KO_APPLY_ONLY)
def test_ko_applicability_kept_apart(text):
    assert KO_APPLY.search(text) and not ko_split(text)


@pytest.mark.parametrize("text", TW_POSITIVE)
def test_tw_split_found(text):
    assert tw_split(text)


@pytest.mark.parametrize("text", ZH_NEGATIVE + DECREE_DATED[1:])
def test_zh_tw_single_not_split(text):
    assert not tw_split(text)


def test_decree_dated_is_not_a_split():
    assert KO_DECREE.search(DECREE_DATED[0]) and not ko_split(DECREE_DATED[0])


def test_transfer_detectors_do_not_cross_languages():
    """The KO rule never fires on Chinese text and the TW rule never on Korean text."""
    assert not any(ko_split(t) for t in TW_POSITIVE + ZH_NEGATIVE)
    assert not any(tw_split(t) for t in KO_POSITIVE)


# FLAG-30135 reconciled 16 Dec 16:50Z (main b0723533, repo_prov.commencement.mark wired in folder.py): kept as a regression guard
def test_split_commencement_marked_on_version_record():
    """Proposed interface (as clml meta.py marks several ComingIntoForce dates ext.parts_unstated):
    compiler.frontends.repo_prov.commencement.mark(text, lang) -> {"parts_unstated": bool, ...}.
    Invariant: whenever the detector fires, the record is marked; a single commencement is not."""
    mod = importlib.import_module("compiler.frontends.repo_prov.commencement")
    got = [bool(mod.mark(t, "ko").get("parts_unstated")) for t in KO_POSITIVE + KO_NEGATIVE]
    got += [bool(mod.mark(t, "zh-Hant").get("parts_unstated")) for t in TW_POSITIVE + ZH_NEGATIVE]
    want = [True] * len(KO_POSITIVE) + [False] * len(KO_NEGATIVE)
    want += [True] * len(TW_POSITIVE) + [False] * len(ZH_NEGATIVE)
    assert got == want
