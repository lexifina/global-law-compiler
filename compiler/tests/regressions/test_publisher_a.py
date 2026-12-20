import pytest
labels = pytest.importorskip('compiler.frontends.publisher.labels')


def test_composite_labels():
    a, b = 'Section 1(12)', 'Section 11(2)'
    assert labels.canon(a) != labels.canon(b) or not labels.canon(a)
