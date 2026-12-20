"""Extra positive integer probe types.
For sequence_panel1 omitting a single guard is the target. These target other changes.
All pairs consist of vector and required start; pass the SAME probe to both predicates.
"""
def extras(n,anchored):
    assert n>=3
    base=tuple(range(2,n+2))
    # Strictly increasing from the anchor, final step 2. Endpoints coincide modulo n.
    yield 'gap',(base[:-1]+(n+2,),2)
    # Unsorted and unique, endpoints unchanged. Middle replacement collides modulo n.
    yield 'interior',((2,n+2)+base[2:],2)
    if anchored:yield 'offset',(base,2)
