"""A repeated rendition must not buy credit for unread text."""
from glcv.checks import coverage


def test_shared_text_mass():
    class Index:
        def rows(self, name):
            assert name == 'text'
            return self.texts.values()
        def text_bytes(self, key):
            return b'x'*100
        def own_pieces(self, n):
            yield n['text'], 0, 100
    ix = Index()
    ix.b = ix
    ix.texts = {k:{'text_sha256':k} for k in ('a','b')}
    ix.nodes = [{'text':k,'kind':kind} for k,kind in [('a','provision'),('a','provision'),('b','unparsed')]]
    num,den = coverage(ix)['structured']
    assert 0 < num < .99*den
