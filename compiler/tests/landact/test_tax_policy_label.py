"""Tax list rows: a tax-effort tree (P7) or a scope policy; the skip label says which."""
from compiler.frontends.landact import run


def test_policy_rows_say_policy(tmp_path):
    lst = tmp_path / "tax_sha.tsv"
    lst.write_text("a" * 64 + "\tAD\tad/mirror_x.json\teurope/ad/law/x.md\n"
                   + "b" * 64 + "\tDM\tpolicy:no-tax-acts-content\t/data/lint/local/x.md\n")
    tax = run.tax_profiles(str(lst))
    assert run.skip_reason(tax["a" * 64]) == "tax profile (P7)"
    assert run.skip_reason(tax["b" * 64]) == "policy: no tax acts content"
