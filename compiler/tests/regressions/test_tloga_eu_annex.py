"""EU printed designation boundaries, FLAG-10338 (B1 0d19f415)."""
import pytest

labels = pytest.importorskip('compiler.frontends.fmx.labels')
compound = pytest.mark.xfail(reason='FLAG-10338: designation truncated at separator', strict=False)


@pytest.mark.parametrize('printed,title', [
    ('ANNEX XIII', '\nGeneral rules'),
    ('ANNEX IIa', ' SOIL ANALYSIS'),
    ('ANNEX II', ' SOIL ANALYSIS'),
    ('APPENDIX 2', '. Definitions'),
    ('ANNEX I', '\nA list of documents'),
    pytest.param('ANNEX XIII.1', '\nTypes of posts during the transitional period', marks=compound),
    pytest.param('ANNEX II B', '\nSOIL ANALYSIS', marks=compound),
    pytest.param('ANNEX II C', '\nSAMPLING AND ANALYSIS METHODS', marks=compound),
    pytest.param("ANNEX E (II)", "\nConditions", marks=compound),
    pytest.param("ANNEX A.2", "\nEquipment", marks=compound),
    pytest.param("ANNEX III-D", "\nHeadlamps", marks=compound),
    pytest.param("Appendix 3.1", "\nChronological order", marks=compound),
    pytest.param('ANNEX 22-01', '\nNotes', marks=compound),
])
def test_annex_step(printed, title):
    raw = labels.annex_label(printed + title)
    assert raw == printed
    step = labels.canon(raw)
    assert step == labels.canon(printed)
    assert labels.roundtrip_ok(printed, step)
    assert labels.unescape(step) == printed.split(' ', 1)[1].replace(' ', '').replace('(', '').replace(')', '').lower()


@compound
def test_paired_xml_titles():
    """Frozen two-store controls: bind full titles, not just first tokens."""
    import hashlib
    import json
    import os
    from pathlib import Path
    path = os.getenv('P3_EU_SUFFIX_0D19F415')
    if not path:
        pytest.skip('set P3_EU_SUFFIX_0D19F415 to verifier suffix.json')
    raw = Path(path).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == 'c442eb69a5d6b7af7cbb78d921fae07da3380dd0128d276b36e959064f6c7b19'
    rows = json.loads(raw)['controls']
    assert len(rows) == 66
    bad = []
    for x in rows:
        a, b = x['title_span']
        assert len(x['title'].encode()) == b - a
        label = labels.annex_label(x['title'])
        if label != x['expected_label'] or labels.canon(label) != x['expected_step']:
            bad.append((x['i'], a, label, x['expected_label']))
    assert not bad
