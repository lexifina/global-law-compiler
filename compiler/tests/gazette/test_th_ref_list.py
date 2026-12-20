"""B1.7 TH 17186429: a wrapped list of section references ('...ตามมาตรา ๗๑\nมาตรา ๗๓ มาตรา ๗๔ และมาตรา ๘๒')
is not a section start; the real sections around it still split."""
from compiler.tests.gazette.test_adapter import rec, bundle, all_pass       # noqa: E402


def prov(b):
    return [r for r in b.rows("node") if r["kind"] == "provision"]


TH = ("---\ntitle: พระราชบัญญัติทดสอบ\nlanguage: th\n---\nพระราชบัญญัติทดสอบ\n\n"
      "มาตรา ๖๔ ให้คณะกรรมการมีหน้าที่และอำนาจ ดังต่อไปนี้\n"
      "(๑) เสนอแนะต่อรัฐมนตรีเกี่ยวกับการออกกฎกระทรวงตามมาตรา ๗๑\n"
      "มาตรา ๗๓ มาตรา ๗๔ และมาตรา ๘๒\n"
      "(๒) มีคำสั่งตามมาตรา ๖๘\n\n"
      "มาตรา ๖๕ ให้รัฐมนตรีรักษาการตามพระราชบัญญัตินี้\n")


def test_thai_wrapped_reference_list_is_not_a_section():
    b, [(tid, st)] = bundle([(rec("th3", unit="2:th-gazette"), TH.encode())])
    p = prov(b)
    assert [x["ext"]["path"][-1] for x in p] == ["art:64", "art:65"]
    all_pass(b)
