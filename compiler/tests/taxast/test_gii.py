"""FLAG-20289: a section span can start at the first P, after its heading."""
import pytest

from compiler.frontends.taxast import bundle, exporter
from .test_b17_spans import _doc, _imp, norm


def load(metadata, title="Höhe", before="", kind="section", crossing=False):
    body = '<P>(1) Die Höhe folgt.</P>'
    xml = ('<dokumente>\r\n' + before + '<norm id="α"><metadaten>' + metadata +
           '</metadaten><textdaten>' + body + '</textdaten></norm></dokumente>')
    raw = xml.encode()
    a = raw.index(body.encode())
    doc = _doc(title, raw, '(1) Die Höhe folgt.',
               dict(start=a, end=len(raw) if crossing else a + len(body.encode())))
    doc['nodes'][0]['kind'] = kind
    doc.update(cc='DE', lang='de')
    doc['source'].update(file='unit.xml', parser='p_gii_xml')
    rows = _imp(doc, raw)['nodes']
    # Heading changes must survive stored projection *and* reverse byte equality.
    bundle.core_segments(rows, rows[1]['segments'][0][0], len(norm(raw)))
    assert exporter.dumps(exporter.export_imported(bundle.export_rows(rows), raw)) == exporter.dumps(doc)
    return rows, norm(raw)


TITLE = '<titel format="XML">Höhe</titel>'
PRIOR = '<norm><metadaten>' + TITLE + '</metadaten></norm>'


def test_section_anchor_precedes_body_in_same_norm():
    rows, text = load(TITLE, before=PRIOR)
    h, = [r for r in rows if r['kind'] == 'heading']
    start = text.index(b'>H', text.index(b'<norm id=')) + 1
    _, a, e, role = h['ext']['tax']['seg'][0]
    assert role == 'evidence' and a == start and text[a:e].decode() == 'Höhe'
    assert h['segments'][0][1:3] == [a, e]
    assert rows[1]['ext']['tax']['seg'][0][1] == text.index(b'<P>')


@pytest.mark.parametrize('meta', ['', '<titel>Andere Höhe</titel>', '<titel>Höhe der Sätze</titel>',
                                 '<!--' + TITLE + '-->', '<![CDATA[' + TITLE + ']]>',
                                 '<other>' + TITLE + '</other>', TITLE + TITLE,
                                 '<foo name="Höhe"/>'])
def test_no_evidence_from_prose_previous_norm_substring_or_hidden(meta):
    rows, _ = load(meta, before=PRIOR)
    assert len(rows) == 2
    assert rows[1]['ext']['tax']['title_gap'] == 'title_unproved'


def test_cannot_cross_norm_or_lend_section_heading_to_formula():
    assert len(load(TITLE, crossing=True)[0]) == 2
    assert len(load(TITLE, kind='formula')[0]) == 2


def test_division_needs_its_own_slot():
    div = '<gliederungseinheit><gliederungstitel>Höhe</gliederungstitel></gliederungseinheit>'
    rows, text = load('<titel>Andere</titel>' + div, kind='chapter')
    h, = [r for r in rows if r['kind'] == 'heading']
    assert h['segments'][0][1] == text.index(b'>H') + 1
    assert len(load(TITLE, kind='part')[0]) == 2
    assert len(load(div)[0]) == 2


def test_invalid_xml_has_no_heading_proof():
    assert len(load(TITLE + '<x>')[0]) == 2
