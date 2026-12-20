"""Extract ordered text identifiers from a stored rendition (not a source)."""


def layer_keys(rendition, inline=None):
    components = (rendition.get('components') or
                  (rendition.get('ext') or {}).get('components') or
                  [rendition.get('text') or inline])
    if not isinstance(components, list):
        raise ValueError('component list expected')
    keys = []
    for item in components:
        # Some profiles include the extraction recipe with each text.
        value = item[0] if isinstance(item, list) and item else item
        if not isinstance(value, str) or not value:
            raise ValueError('component lacks a text identifier')
        keys.append(value)
    return tuple(keys)


def binding(components, claim, raw, owners):
    """Classify a direct acquisition against *all* component source edges.

    Supply the acquisition digest and complete per-layer acquisition→digest
    maps (reject conflicting duplicates upstream). This tests existence of
    a link, not whether every layer must come from this acquisition. Even a
    digest match by another owner does not establish provenance.
    """
    if not components or not claim or not raw:
        raise ValueError('need ordered components and a resolved claim')
    links = [owners.get(x, {}) for x in components]
    if any(claim in m and m[claim] != raw for m in links):
        return 'conflict'
    if claim in links[0]:
        return 'first'
    if any(claim in m for m in links):
        return 'other'
    if any(not m or any(not q or not h for q, h in m.items()) for m in links):
        return 'incomplete'
    return 'alias_candidate' if any(raw in m.values() for m in links) else 'outside'
