"""B1: distinguish held Dutch copies from receipt-backed candidates before drawing."""
import hashlib
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from contextlib import ExitStack


def test_receipt_before_draw():
    from p6courts import b1

    with TemporaryDirectory() as tmp, ExitStack() as stack:
        d = Path(tmp)
        rows = []
        for key in ('known', 'missing', 'other'):
            rows.append(dict(decision_id=key, official_identifier='ECLI:NL:HR:2000:' + key.upper(),
                             file=key + '.xml', official_url='https://example.invalid/' + key))
            (d / rows[-1]['file']).write_bytes(b'<doc/>' if key != 'missing' else b'<doc />')
        (d / 'decisions.csv').write_text('decision_id\nknown\nmissing\nother\n')
        digest = hashlib.sha256(b'<doc/>').hexdigest()
        ledger = {digest: ('receipt', 'https://example.invalid/?id=' + rows[0]['official_identifier'])}
        stack.enter_context(patch.object(b1, 'COURTS', ('nl-hr',)))
        stack.enter_context(patch.object(b1.run, 'listing', return_value=(tmp, rows)))
        stack.enter_context(patch.object(b1.run, 'nl_ledger', return_value=ledger))
        assert b1.run.nl_receipt(rows[0], digest)
        assert not b1.run.nl_receipt(rows[2], digest)
        items, _ = b1.items_all(tmp)
        selected = [items[i][2]['decision_id'] for i in b1.draw(items)]
        assert selected == ['known'], selected
