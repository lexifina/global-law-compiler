"""Default B1 cohort: size and text-layer eligibility decided before the seeded draw."""
import json
import sys

import pytest
from compiler.frontends.un_pdf import b1, run
from test_b1_receipts import corpus


def test_layer_pool_before_draw(tmp_path, monkeypatch):
    frozen, docs, calls = corpus(tmp_path, monkeypatch)
    eligible, excluded = b1.layer_pool(frozen, docs, workers=1)
    # receipts do not narrow the default cohort; size and blank layer do
    assert eligible == ['unts-i-1', 'unts-i-2', 'unts-i-3', 'unts-i-4']
    assert [(r['id'], r['reason']) for r in excluded] == [('unts-i-5', 'too_large'), ('unts-i-6', 'no_text_layer')]
    for r in excluded:
        assert r['source_sha256'] == docs[r['id']]['sha256'] and r['bytes'] > 0 and r['path']
    assert '5.pdf' not in calls  # too large: never extracted


def test_layer_pool_rejects_drift(tmp_path, monkeypatch):
    frozen, docs, calls = corpus(tmp_path, monkeypatch)
    (tmp_path / '2.pdf').write_bytes(b'z')
    with pytest.raises(ValueError, match='hash'):
        b1.layer_pool(frozen, docs, workers=1)
    with pytest.raises(ValueError):
        b1.layer_pool(frozen + frozen[:1], docs, workers=1)


def test_draw_ignores_excluded(tmp_path, monkeypatch):
    frozen, docs, calls = corpus(tmp_path, monkeypatch)
    eligible, _ = b1.layer_pool(frozen, docs, workers=1)
    s = b1.draw(eligible)
    assert set(s) <= set(eligible) and 'unts-i-5' not in s and 'unts-i-6' not in s
    assert s == b1.draw(list(eligible))


def test_stated_sample_is_taken_as_it_is(tmp_path):
    from compiler.frontends.un_pdf.b1 import stated_sample
    frozen = [[k, k + ".pdf", "0" * 64] for k in ("a", "b", "c")]
    f = tmp_path / "sample.txt"
    f.write_text("c\na\n")
    assert stated_sample(f, frozen) == ["a", "c"]
    for bad in ("", "a\na\n", "a\nz\n"):
        f.write_text(bad)
        try:
            stated_sample(f, frozen)
        except ValueError:
            continue
        raise AssertionError(bad)
