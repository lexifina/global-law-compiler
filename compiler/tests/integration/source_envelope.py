"""Secondary comparison when adding the input bytes as a layer."""


def anchor(work, layers, sources):
    """Return work, primary digest and unique source digest for comparison.

    sources contains one digest per eligible acquisition of the first
    layer. Additional markup is allowed only if it is exactly those source
    bytes. Check uniqueness of the result in each generation and compare
    only intervals in the primary layer. Not a claim of equal renditions.
    """
    digests = tuple(sources)
    if len(digests) != 1 or not digests[0] or not work or not layers or not layers[0]:
        raise ValueError('unbound primary layer')
    source = digests[0]
    if len(layers) != 1 and not (
            len(layers) == 2 and layers[1] == source != layers[0]):
        raise ValueError('independent or repeated layer')
    return work, layers[0], source
