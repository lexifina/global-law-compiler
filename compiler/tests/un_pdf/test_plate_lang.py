"""A page whose common words leave its language undecided takes the language of a printed
language plate on it ("SPANISH TEXT -- TEXTE ESPAGNOL"), not the language of the page before."""
from compiler.frontends.un_pdf import adapter

DA = "Regeringen og banken skal til det som er fastsat i denne overenskomst og af parterne.\n"
ES = "El valor de las mercancias y la cuenta de la orden del banco de la republica y la junta.\n"


def pages(*texts):
    data, pm, a = b"", [], 0
    for i, t in enumerate(texts, 1):
        b = t.encode()
        pm.append([i, a, a + len(b)])
        data += b
        a += len(b)
    return data, pm


def heads(data, pm):
    return [(info[0], info[1], info[2], info[5]) for kind, s, e, info, run in adapter.plan(data, pm)
            if kind == "provision"]


def test_plate_settles_an_undecided_page():
    p1 = "".join(f"Art. {n}\n{DA}" for n in (1, 2, 3))
    p2 = "SPANISH TEXT --    TEXTE ESPAGNOL\n\n" + "".join(f"Art. {n}\n{ES}" for n in (1, 2, 3))
    p3 = "".join(f"Art. {n}\n{DA}" for n in (4, 5))
    assert adapter.lang(p2) is None
    assert adapter.plate_lang(p2) == "es"
    data, pm = pages(p1, p2, p3)
    h = heads(data, pm)
    first = h[0][2]
    da4 = [x for x in h if x[1] == 4]
    assert da4 and da4[0][2] == first and da4[0][3] == 0   # Danish article 4 goes on from Danish article 3
    runs = {x[2] for x in h if x[1] == 1}
    assert len(runs) == 2                  # the Spanish text is a run of its own


def test_plate_names():
    assert adapter.plate_lang("[ FRENCH TEXT \u2013 TEXTE FRAN\u00c7AIS ]") == "fr"
    assert adapter.plate_lang("DANISH TEXT -- TEXTE DANOIS") == "da"
    assert adapter.plate_lang("The Spanish text of this article") is None
    assert adapter.plate_lang("SPANISH TEXT -- TEXTE ESPAGNOL\nFRENCH TEXT -- TEXTE FRANCAIS") is None
