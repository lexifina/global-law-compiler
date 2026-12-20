"""Printed label and quoted static target: keep the last section sign distinct."""
from fixtures.synth import build, N
from glcv.checks import run_all
from test_global_adjacent_quotes import CASES
import unittest


def fixture(label):
    def insert(builder):
        data = (label + " «§ 3»").encode()
        source, acq = builder.source(data, "xx/printed.txt")
        text = builder.text(source, acq, data)
        offset = data.rindex("§".encode())
        end = offset + len("§ 3".encode())
        quote = N("quote", (offset-2, len(data)), [N("paragraph", (offset-2, len(data)))])
        part = N("provision", (0, len(data)), [N("heading", (0, offset-2)), quote],
                 label_raw=label, label_source="text")
        _, nodes = builder.tree("w:xx/printed", "2021-01-01", text,
                                N("instrument", (0, len(data)), [part]))
        for n in nodes.values():
            n["ord_source"] = "file_order"
        own = next(k for k, n in nodes.items() if n["kind"] == "paragraph")
        builder.add("reference", dict(ref_id="printed", from_key=own, span=[text, offset, end],
                                      role="citation", temporal_mode="static", static_date="2021-01-01",
                                      resolution="resolved", target_instrument="w:ee/muudetav", target_path="#par:3"))
    bundle = build(extra=[insert])
    bundle.manifest["releasable"] = True
    return bundle


def errors(b):
    return {x["check"] for x in run_all(b)[0] if not x["ok"]}


class PrintedContext(unittest.TestCase):
    def test_controls(self):
        for frame, label in CASES.items():
            with self.subTest(frame=frame):
                b = fixture(label)
                self.assertEqual(errors(b), set())
                r = b.rows("reference")[-1]
                text, lo, hi = r["span"]
                self.assertEqual(b.blobs[text][lo:hi].decode(), "§ 3")
                for table, field, value, check in [
                    ("node", "kind", "missing_kind", "C02_enums"),
                    ("acquisition", "licence", "unknown", "C01_acquisition"),
                    ("opinion", "node", r["from_key"], "K04_opinions"),
                    ("reference", "target_path", "#par:4", "C05_references"),
                    ("reference", "static_date", "2022-01-01", "C05_references"),
                    ("reference", "from_key", b.rows("node")[-4]["node_key"], "C05_references"),
                    ("reference", "target_instrument", r["from_key"], "C05_references"),
                ]:
                    row = b.rows(table)[-1]
                    old, row[field] = row[field], value
                    self.assertIn(check, errors(b), field)
                    row[field] = old
                r.update(static_date="2022-01-01", target_path="#par:4")
                self.assertEqual(errors(b), set())
