import pytest
from glcv.hosts import host_is, host_of

@pytest.mark.parametrize("url,auth,ok", [
    ("https://rgd.legalaffairs.gov.tt/Laws2/Alphabetical_List/lawspdfs/76.01.pdf", "irs.gov", False),
    ("https://www.irs.gov/pub/irs-pdf/p15.pdf", "irs.gov", True),
    ("https://irs.gov/", "irs.gov", True),
    ("https://notirs.gov/x", "irs.gov", False),
    ("https://irs.gov.evil.example/x", "irs.gov", False),
    ("https://example.org/irs.gov/page", "irs.gov", False),     # path, not host
    ("https://WWW.IRS.GOV./x", "irs.gov", True),
    ("https://user@www.irs.gov:443/x", "irs.gov", True),
])
def test_host_labels(url, auth, ok):
    assert host_is(url, auth) is ok

def test_host_of():
    assert host_of("https://rgd.legalaffairs.gov.tt/a") == "rgd.legalaffairs.gov.tt"
