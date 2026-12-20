"""A release named by its DOI resolver address is a release (FLAG-20257); other hosts and negations are not."""
import pytest
from compiler.frontends.courts import adapter

CZ = ("Paulík et al., Czech Constitutional Court Dataset (1993–2023), https://doi.org/10.5281/zenodo.10591110 ; "
      "ZIP SHA-256 fdb69155f1960094826152fd07390e43c0512f7ba9b97fa8c3f57df6c13cd7d9; ccc_texts.rds")


@pytest.mark.parametrize("src,want", [
    (CZ, "doi:10.5281/zenodo.10591110"),
    ("Dataset at http://dx.doi.org/10.5281/zenodo.123 (CC BY 4.0)", "doi:10.5281/zenodo.123"),
    ("Dataset at doi.org/10.5281/zenodo.77", "doi:10.5281/zenodo.77"),
])
def test_resolver_address_is_a_release(src, want):
    p = adapter.provenance(dict(source=src))
    assert p["release"] == want and not p.get("retrieval_gap")


@pytest.mark.parametrize("src", [
    "Copy at https://example.org/doi.org/10.5281/zenodo.10591110",
    "Copy at https://notdoi.org/10.5281/zenodo.10591110",
    "Copy at https://doi.org.example.net/10.5281/zenodo.10591110",
    "not retrieved from https://doi.org/10.5281/zenodo.10591110",
    "https://doi.org/ without a value",
    "release unavailable: https://doi.org/10.5281/zenodo.10591110",
])
def test_other_hosts_and_negations_are_not(src):
    p = adapter.provenance(dict(source=src), court="zz-none")
    assert p["release"] is None and p["retrieval_gap"]
