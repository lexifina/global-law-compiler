"""Exact host matching for publisher/authority rules (used when verifying ownership maps).
A host matches an authority only on whole DNS labels: the host itself or a subdomain of it.
Substring tests on a URL are wrong: rgd.legalaffairs.gov.tt contains "irs.gov" but is not irs.gov."""
from urllib.parse import urlsplit

def host_of(url):
    h = (urlsplit(url if "//" in url else "//" + url).hostname or "").rstrip(".").lower()
    return h

def host_is(url, authority):
    h, a = host_of(url), authority.rstrip(".").lower()
    return h == a or h.endswith("." + a)
