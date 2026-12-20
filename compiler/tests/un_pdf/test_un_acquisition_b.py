"""A derived PDF should retain its parent-volume witness (FLAG-20161); timestamps are never synthesised."""
import json
from compiler.frontends.un_pdf import adapter as a


def _acq(ds):
    out = {}
    a._source(out, dict(path='sample.pdf', document_source=ds), b'pdf',
              lambda t, r: out.setdefault(t, []).append(r))
    return out['acquisition'][0]


def test_parent_volume():
    ds = dict(url='https://example.invalid/volume.pdf', source_sha256='d'*64,
              pdf_page_from=41, pdf_page_to=516)
    acq = _acq(ds)
    witness = json.dumps(acq)
    assert all(str(ds[k]) in witness for k in ds)
    pw = acq['ext']['parent_witness']
    assert pw['source_sha256'] == 'd'*64 and pw['pdf_page_from'] == 41 and pw['pdf_page_to'] == 516
    assert acq['source_sha256'] != 'd'*64      # the parent digest is linked, not the child's digest


def test_section_map_kept():
    sm = "{'ar': 43, 'zh': 128, 'en': 202, 'fr': 272, 'ru': 323, 'es': 402}"
    acq = _acq(dict(url='u', source_sha256='e'*64, pdf_page_from='41', pdf_page_to='516',
                    authentic_language_section_source_pages=sm, following_cover_page='None'))
    pw = acq['ext']['parent_witness']
    assert pw['authentic_language_section_source_pages'] == sm
    assert 'following_cover_page' not in pw


def test_no_synthesised_instant():
    acq = _acq(dict(url='u', retrieved_date_utc='2026-12-15'))
    assert 'retrieved_at' not in acq and acq['ext']['retrieved_date'] == '2026-12-15'
    acq = _acq(dict(url='u', retrieved_at_utc='2026-12-15T12:29:00.908251+00:00'))
    assert acq['retrieved_at'] == '2026-12-15T12:29:00.908251Z'
    assert acq['ext']['retrieved_at_as_held'] == '2026-12-15T12:29:00.908251+00:00'


def test_acquisition_id_unchanged_by_witness():
    a1 = _acq(dict(url='u', retrieved_date_utc='2026-12-15'))
    a2 = _acq(dict(url='u', retrieved_date_utc='2026-12-15', source_sha256='f'*64, pdf_page_from=1))
    assert a1['acquisition_id'] == a2['acquisition_id']
