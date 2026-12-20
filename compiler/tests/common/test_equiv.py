"""The shared scanner (common.xmlspan) gives the same elements, tokens, attributes and texts as the pinned
copies it replaces: clml/scan.py in this branch, fmx/scan.py (glc-p3-eu, blob 8ee3f5a) and
publisher/scan.py (glc-f-publisher, blob a6ef091), read from the repository by blob id. Inputs: edge cases
plus held UK publisher files (first 200 of the dev sample list, if the corpus is held here)."""
import gzip, importlib.util, os, subprocess, sys, tempfile, unittest
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..")))
from compiler.frontends.clml import scan as clml_scan
from compiler.frontends.common import xmlspan

REPO = os.environ.get("GLC_REPO", "/data/lint/glc.git")
BLOBS = {"fmx": "8ee3f5a", "publisher": "a6ef091"}
CORPUS = os.environ.get("GLC_UK_CORPUS", "/data/lint/nat2/corpora/united-kingdom-uk-publisher-originals-law")
SAMPLE = os.path.join(os.path.dirname(__file__), "..", "clml", "fixtures", "uk_dev200.txt")

CASES = [b'<r>1<![CDATA[2]]>3</r>', b'<r>x&#x20;&#38;lt;<![CDATA[&gt;]]></r>',
         '\ufeff<r a=">">六<c/>e\u0301𠮷</r>'.encode(), b'<r>\r\n&#13;<![CDATA[a\rb]]></r>',
         b'<r><!-- comment -->a<b>c</b>d</r>', b"<r a='x>y' b=\"p'q\"><s/></r>",
         b'<r xmlns:p="urn:1"><p:a xmlns:p="urn:2" p:k="2" k="3"/><p:b/></r>',
         b'<r xmlns="urn:d"><a xmlns=""><b/></a></r>', b'<r>&#49;2&#x33;4</r>', b'<r>&amp;amp;&#38;#38;</r>',
         b'<r><![CDATA[<x>&amp;]]]]><![CDATA[>]]></r>', '<r>§ 1 – ä</r>'.encode(),
         b'<?xml version="1.0"?>\n<!DOCTYPE r>\n<r><?pi x?>t</r>']
BAD = [b'<a></b>', b'<a/><b/>', b'<a>', b'<r>\xff</r>', b'', b'<a><b></a></b>']


def load(name, blob):
    try:
        src = subprocess.run(["git", "-C", REPO, "cat-file", "-p", blob], capture_output=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError):
        return None
    d = tempfile.mkdtemp()
    p = os.path.join(d, name + "_scan.py")
    with open(p, "wb") as f:
        f.write(src)
    spec = importlib.util.spec_from_file_location(name + "_scan", p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def view(m, data):
    try:
        els, texts = m.scan(data)
    except Exception as e:  # each copy has its own ScanError class: compare the outcome by name and message
        return ("error", type(e).__name__, str(e))
    e = [(x.i, x.name, x.qname, x.start, x.end, x.parent, list(x.children), dict(x.attrs)) for x in els]
    ns = [sorted(m.ns_map(els, x.i).items()) for x in els]
    return e, ns, list(texts), [m.text_of(data, t) for t in texts]


class Equivalence(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.mods = {"clml": clml_scan, **{k: load(k, b) for k, b in BLOBS.items()}}

    def inputs(self):
        yield from CASES + BAD
        if os.path.exists(SAMPLE) and os.path.isdir(CORPUS):
            import csv
            with open(os.path.join(CORPUS, "data", "manifest.tsv"), encoding="utf-8", newline="") as f:
                man = {r["id"]: r["xml"] for r in csv.DictReader(f, delimiter="\t")}
            for i in open(SAMPLE, encoding="utf-8").read().split():
                with gzip.open(os.path.join(CORPUS, man[i]), "rb") as f:
                    yield f.read()

    def test_same(self):
        n = 0
        for data in self.inputs():
            want = view(xmlspan, data)
            for k, m in self.mods.items():
                if m is None:
                    continue
                with self.subTest(copy=k, data=data[:60]):
                    self.assertEqual(view(m, data), want)
            n += 1
        self.assertGreaterEqual(n, len(CASES) + len(BAD))

    def test_bad(self):
        for data in BAD:
            with self.subTest(data=data), self.assertRaises(xmlspan.ScanError):
                xmlspan.scan(data)

    def test_one_pass_references(self):
        data = b'<r>&#38;lt;&amp;amp;&#49;2</r>'
        _, t = xmlspan.scan(data)
        self.assertEqual("".join(xmlspan.text_of(data, x) for x in t), "&lt;&amp;12")

    def test_utf8_offsets(self):
        data = '<r>六<b a="𠮷">x</b></r>'.encode()
        els, _ = xmlspan.scan(data)
        self.assertEqual(data[els[1].start:els[1].end], '<b a="𠮷">x</b>'.encode())


if __name__ == "__main__":
    unittest.main()
