"""A conservative serving probe, not a second resolver or an issuance policy."""
from compiler.ids.canon import is_key, is_minted, is_sha256, norm_text
from compiler.ids.keys import pexpr_key


def witness(crosswalk, tombstones, generation, pair, work, evidence, identifiers=()):
    """Probe a checked generation with independently witnessed owner and evidence.

    ``evidence`` is local to the reader: node -> (words, source hash, may_issue).
    Neither the citation nor the result exposes the reader's occurrence index.
    Resolve every identifier as supplied; historical ambiguity is not a redirect.
    """
    p, e = pair
    if not is_minted(p, 'provision') or not is_key(e, 'pexpr'):
        raise ValueError('bad citation pair')
    crosswalk.registry.require(p)
    if crosswalk.registry.is_retired(p):
        raise ValueError('retired')
    for scheme, token in identifiers:
        lookup = crosswalk.lookup(scheme, token)
        if lookup != {'outcome': 'resolved', 'targets': [p], 'retired': []}:
            raise ValueError('missing or conflicting alias')
    found = set()
    for row in crosswalk.generation(generation):
        if (row['provision_key'], row['pexpr']) != (p, e):
            continue
        if row['work'] != work:
            raise ValueError('owner mismatch')
        if not row['address'] or row['flags']:
            raise ValueError('unverified address or open flags')
        words, source, allowed = evidence[row['new_occurrence']]
        if allowed is not True or not is_sha256(source):
            raise ValueError('nonissuing evidence')
        tombstones.check_served([source])
        if pexpr_key(words) != e:
            raise ValueError('text mismatch')
        found.add(norm_text(words))
    if len(found) != 1:
        raise ValueError('missing or conflicting words')
    return found.pop()
