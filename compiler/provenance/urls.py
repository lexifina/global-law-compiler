"""Official URL class: publisher, mirror (an aggregator or private copy), archive, or none.
Host lists as in the errors ledger's provenance back-fill (detect/provenance.py, 17 Dec 2026)."""
MIRROR = ('legallaw.ul.edu.lb', 'etaamb.openjustice.be', 'faolex.fao.org', 'fao.org/faolex', 'ilo.org/dyn/natlex',
          'wipo.int/wipolex', 'lexml', 'jurisway', 'refworld.org', 'ecolex.org', 'lexadin', 'worldlii.org', 'commonlii.org',
          'paclii.org', 'saflii.org', 'kenyalaw.org/lex', 'chanrobles', 'lawphil.net', 'ministeriopublico.pt')
ARCHIVE = ('web.archive.org', 'archive.org', 'archive.today', 'archive.ph', 'webcache')


def url_class(u):
    if not isinstance(u, str) or not u.strip():
        return "none"
    u = u.lower()
    if any(h in u for h in ARCHIVE):
        return "archive"
    if any(h in u for h in MIRROR):
        return "mirror"
    return "publisher"
