"""When a direct claim is absent from a layer, quantify observed differences."""


FIELDS = ('source_sha256', 'licence', 'path', 'commit', 'retrieved_from',
          'retrieved_at', 'holding', 'rights', 'terms_ref', 'official_url')


def different_owners(claim, layer_claims, acquisitions):
    """Fields differing from the explicit acquisition on any alternative.

    Use only within a single acquisition namespace and for one-component
    renditions. The empty set means no observed difference on these axes,
    not permission to substitute one acquisition for another.
    """
    other = set(layer_claims)
    if (not claim or not other or claim in other or
            any(not q or q not in acquisitions for q in other | {claim})):
        raise ValueError('expected a resolved but disjoint acquisition set')
    direct = acquisitions[claim]
    return {k for q in other for k in FIELDS
            if direct.get(k) and acquisitions[q].get(k)
            and direct[k] != acquisitions[q][k]}


def triplet(claim, layer, links, sources):
    """Give both source digests in order around a layer digest.

    links holds *all* (acquisition, source digest) pairs for this layer.
    A matching acquisition anywhere rules out an absent-owner finding.
    Unresolved or conflicting links and non-singleton alternatives require
    a different check. Layer equality alone is not an ownership check.
    """
    rows = set(links)
    if (not layer or not claim or not sources.get(claim) or not rows or
            any(not q or not digest or sources.get(q) != digest
                for q, digest in rows)):
        raise ValueError('unresolved or inconsistent source link')
    if (claim, sources[claim]) in rows:
        return None
    if len(rows) != 1:
        raise ValueError('multiple alternative owners')
    return sources[claim], layer, rows.pop()[1]
