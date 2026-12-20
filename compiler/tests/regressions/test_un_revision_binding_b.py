"""A retrieval instant distinguishes receipts even on the same calendar day."""
import pytest
pytest.importorskip("compiler.frontends.un_pdf")


@pytest.mark.parametrize('later, distinct', [
    ('2026-12-15T01:02:03+00:00', False),
    ('2026-12-15T01:02:04Z', True),
])
def test_un_receipt_instant(later, distinct):
    from compiler.frontends.un_pdf.adapter import _source
    rows = {}

    def add(table, row):
        rows.setdefault(table, []).append(row)

    for utc in ['2026-12-15T01:02:03Z', later]:
        rec = {'path': 'example.pdf', 'document_source': {
            'retrieved_date_utc': '2026-12-15', 'retrieved_at_utc': utc,
            'url': 'https://example.invalid/example.pdf'}}
        _source(rows, rec, b'unchanged', add)
    a, b = rows['acquisition']
    assert (a['retrieved_at'] != b['retrieved_at']) == distinct
    assert (a['acquisition_id'] != b['acquisition_id']) == distinct
