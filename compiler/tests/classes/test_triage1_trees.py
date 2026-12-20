"""Frozen-tree fixtures of TRIAGE1's courts2 classes (PROTOCOL-V4 V4.1 rule 6; TRIAGE1, 18 Dec 2026).

Each fixture is one tree as the build stored it (store rows + the source text of its segments), taken from the
triage reader's examples (glc 8c05f5de central pack ranks; 476fe95d sample draws).  POS: the class detector hits
the tree.  NEG: a document the reader read clean; no TRIAGE1 detector of its country hits it.  The trees are frozen,
so these test the detectors, not the parser.  Class records: /data/lint/work/ast-wave2/classes/courts2/<id>.json.
"""
import gzip
import json
import os

import pytest

from compiler.tests.classes import detect

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fixtures", "trees")
T1 = sorted({c for c, _ in [
    ('courts2/HR-capstart-continuation', 'hr-pack02.json.gz'),
    ('courts2/HR-capstart-continuation', 'hr-pack12.json.gz'),
    ('courts2/HR-operative-caps-heading', 'hr-pack17.json.gz'),
    ('courts2/HRTR-overjoin-separate-line', 'hr-pack06.json.gz'),
    ('courts2/HRTR-overjoin-separate-line', 'tr-pack12.json.gz'),
    ('courts2/HRTR-overjoin-separate-line', 'hr-s476-26.json.gz'),
    ('courts2/TR-sentence-through-quoted-regulation', 'tr-pack04.json.gz'),
    ('courts2/TR-list-labels-no-space', 'tr-pack11.json.gz'),
    ('courts2/TR-party-line-heading', 'tr-pack25.json.gz'),
    ('courts2/TR-request-statement-in-header', 'tr-pack28.json.gz'),
    ('courts2/TR-hard-wrap-split-capstart', 'tr-pack03.json.gz'),
    ('courts2/TR-party-name-continuation', 'tr-pack05.json.gz'),
    ('courts2/TR-party-name-continuation', 'tr-pack14.json.gz'),
    ('courts2/TR-party-name-continuation', 'tr-s476-09.json.gz'),
    ('courts2/BR-vistos-sentence-cut', 'br-s476-17.json.gz'),
    ('courts2/BR-styled-term-cut', 'br-s476-12.json.gz'),
    ('courts2/BR-abbreviation-wrap-cut', 'br-s476-18.json.gz'),
    ('courts2/BR-ementa-numeral-split', 'br-s476-01.json.gz'),
    ('courts2/BR-lone-dash-line-cut', 'br-s476-05.json.gz'),
    ('courts2/BR-heading-merged-into-paragraph', 'br-s476-01.json.gz'),
    ('courts2/BR-heading-merged-into-paragraph', 'br-s476-11.json.gz'),
    ('courts2/BR-esignature-footer-in-paragraph', 'br-s476-08.json.gz'),
    ('courts2/BR-ementa-caption-cut-2', 'br-s476-16.json.gz')
]})
POS = [
    ('courts2/HR-capstart-continuation', 'hr-pack02.json.gz'),
    ('courts2/HR-capstart-continuation', 'hr-pack12.json.gz'),
    ('courts2/HR-operative-caps-heading', 'hr-pack17.json.gz'),
    ('courts2/HRTR-overjoin-separate-line', 'hr-pack06.json.gz'),
    ('courts2/HRTR-overjoin-separate-line', 'tr-pack12.json.gz'),
    ('courts2/HRTR-overjoin-separate-line', 'hr-s476-26.json.gz'),
    ('courts2/TR-sentence-through-quoted-regulation', 'tr-pack04.json.gz'),
    ('courts2/TR-list-labels-no-space', 'tr-pack11.json.gz'),
    ('courts2/TR-party-line-heading', 'tr-pack25.json.gz'),
    ('courts2/TR-request-statement-in-header', 'tr-pack28.json.gz'),
    ('courts2/TR-hard-wrap-split-capstart', 'tr-pack03.json.gz'),
    ('courts2/TR-party-name-continuation', 'tr-pack05.json.gz'),
    ('courts2/TR-party-name-continuation', 'tr-pack14.json.gz'),
    ('courts2/TR-party-name-continuation', 'tr-s476-09.json.gz'),
    ('courts2/BR-vistos-sentence-cut', 'br-s476-17.json.gz'),
    ('courts2/BR-styled-term-cut', 'br-s476-12.json.gz'),
    ('courts2/BR-abbreviation-wrap-cut', 'br-s476-18.json.gz'),
    ('courts2/BR-ementa-numeral-split', 'br-s476-01.json.gz'),
    ('courts2/BR-lone-dash-line-cut', 'br-s476-05.json.gz'),
    ('courts2/BR-heading-merged-into-paragraph', 'br-s476-01.json.gz'),
    ('courts2/BR-heading-merged-into-paragraph', 'br-s476-11.json.gz'),
    ('courts2/BR-esignature-footer-in-paragraph', 'br-s476-08.json.gz'),
    ('courts2/BR-ementa-caption-cut-2', 'br-s476-16.json.gz')
]
NEG = [
    'hr-pack15.json.gz',
    'hr-pack16.json.gz',
    'hr-pack18.json.gz',
    'hr-pack21.json.gz',
    'hr-pack22.json.gz',
    'hr-pack26.json.gz',
    'hr-pack28.json.gz',
    'tr-pack02.json.gz',
    'tr-pack07.json.gz',
    'tr-pack08.json.gz',
    'tr-pack09.json.gz',
    'tr-pack13.json.gz',
    'tr-pack16.json.gz',
    'tr-pack21.json.gz',
    'hr-s476-03.json.gz',
    'hr-s476-06.json.gz',
    'hr-s476-08.json.gz',
    'hr-s476-10.json.gz',
    'hr-s476-13.json.gz',
    'hr-s476-17.json.gz',
    'hr-s476-19.json.gz',
    'hr-s476-22.json.gz',
    'hr-s476-29.json.gz',
    'tr-s476-02.json.gz',
    'tr-s476-03.json.gz',
    'tr-s476-04.json.gz',
    'tr-s476-06.json.gz',
    'tr-s476-07.json.gz',
    'tr-s476-08.json.gz',
    'tr-s476-10.json.gz',
    'tr-s476-11.json.gz',
    'tr-s476-12.json.gz',
    'tr-s476-14.json.gz',
    'tr-s476-15.json.gz',
    'tr-s476-17.json.gz',
    'tr-s476-18.json.gz',
    'tr-s476-19.json.gz',
    'tr-s476-22.json.gz',
    'tr-s476-24.json.gz',
    'tr-s476-27.json.gz',
    'tr-s476-28.json.gz',
    'tr-s476-29.json.gz',
    'tr-s476-30.json.gz'
]


def _hits(name, only):
    with gzip.open(os.path.join(HERE, name), "rt", encoding="utf-8") as f:
        d = json.load(f)
    texts = {k: v.encode("utf-8") for k, v in d["texts"].items()}
    _, hits = detect.detect_tree("courts2", d["rows"], texts.get, unit=d["unit"], only=set(only))
    return hits


@pytest.mark.parametrize("cid,name", POS, ids=["%s:%s" % (c.split("/")[1], n.split(".")[0]) for c, n in POS])
def test_triage1_positive(cid, name):
    assert _hits(name, {cid}), "%s misses %s" % (cid, name)


@pytest.mark.parametrize("name", NEG, ids=[n.split(".")[0] for n in NEG])
def test_triage1_negative(name):
    hits = _hits(name, T1)
    assert not hits, [(h[0], h[3][:80]) for h in hits]


def test_triage1_registered():
    for cid in T1:
        assert cid in detect.REG and detect.REG[cid]["family"] == "courts2", cid
