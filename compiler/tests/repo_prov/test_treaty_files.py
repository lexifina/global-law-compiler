"""A ratifying statute and its treaty both have an article one."""
import pytest

from compiler.frontends.repo_prov import embedded


ROOT = "normativa/legge/2000/123/"
INTRO = ("Allegato\nACCORDO TRA LE PARTI\nLe Parti, desiderose di agevolare gli scambi,\n"
         "hanno convenuto quanto segue:\n")
ARTICLE = "Art. 1.\nIl presente Accordo stabilisce i princìpi generali."
SECOND = "Art. 2.\nIl presente Accordo si applica ai seguenti scambi."


def parsed(text=INTRO + ARTICLE, *, directory="accordo", other=None, num=2, second=SECOND,
           extra=None, unit="n:it", last=True, start=0, end=None, **flags):
    first = ROOT + "allegati/" + directory + "/art-001.md"
    sibling = ROOT + "allegati/" + (other or directory) + "/art-002.md"
    data = text.encode()
    c = dict(file=first, path=["art:1"], **flags)
    s = dict(file=sibling, path=[f"art:{num}"], **(extra or {}))
    blobs = {ROOT+"art-001.md": b"Art. 1.\nAutorizzazione.", ROOT+"art-002.md": SECOND.encode(), first: data}
    chunks = {key: [dict(file=key, path=[f"art:{i}"])] for i, key in enumerate(blobs, 1)}
    chunks[first] = [c]
    if second:
        blobs[sibling] = second.encode()
        chunks[sibling] = [s]
    members = embedded._member_index([(key, None, None, None, value, None) for key, value in blobs.items()],
                                     chunks, unit)
    assert members["art:1"] is None
    e = len(data) if end is None else end
    result = embedded.split_file(data, start, e, "provision", dict(c, _members=members), unit=unit, last=last)
    if result:
        assert embedded._covers(data, start, e, result)
    return result or []


@pytest.mark.parametrize("directory,marker,ann,formula", [
    ("accordo", "Art. 1.", True, "hanno convenuto"),
    ("accordo", "ARTICOLO 1 - Definizioni", False, "hanno concordato"),
    ("trattato", "Articolo 1", True, "Hanno stabilito"),
    ("convenzione", "ART. 1", False, "HANNO CONVENUTO"),
    ("protocollo", "ARTICOLO 1", True, "hanno convenuto"),
    ("allegato", "Art. 1.", True, "hanno convenuto"),
])
def test_separate_treaty_preface(directory, marker, ann, formula):
    title = "accordo" if directory == "allegato" else directory
    pre = INTRO.replace("ACCORDO", title.upper()).replace("hanno convenuto", formula)
    if not ann:
        pre = pre.removeprefix("Allegato\n")
    article = ARTICLE.replace("Art. 1.", marker).replace("Accordo", title.title())
    pieces = parsed(pre + article, directory=directory)
    assert [p["kind"] for p in pieces] == (["heading"] if ann else []) + ["preamble", "provision"]
    own = pieces[-1]
    assert own["orig"] and own["label"] == marker.split(" - ")[0] and "path" not in own
    assert (pre+article).encode()[own["s"]:own["e"]] == article.encode()


@pytest.mark.parametrize("kw", [
    dict(directory="trattato"), dict(second=None), dict(other="protocollo"), dict(num=3),
    dict(second=SECOND.replace("2.", "3.")), dict(extra=dict(contents=True)), dict(extra=dict(context={})),
    dict(second="Art. 2."), dict(second="> "+SECOND), dict(second=SECOND+"\nArt. 3.\nFine."),
    dict(unit="n:fr"), dict(last=False), dict(label_raw="Art. 1."), dict(text="xyz\n"+INTRO+ARTICLE, start=4), dict(end=111),
    dict(contents=True), dict(form=True), dict(reserved=True), dict(join=True), dict(context={}),
    dict(text=INTRO+ARTICLE.replace("1.", "2.")), dict(text=INTRO+"Art. 1."),
    dict(text=INTRO+"Art. 1. del Trattato è sostituito.\n"+ARTICLE), dict(text=INTRO+"> "+ARTICLE),
    dict(text=INTRO+"«"+ARTICLE+"»"), dict(text=INTRO.replace("hanno convenuto", "citano")+ARTICLE),
    dict(text=INTRO+ARTICLE+"\nArt. 2.\nFine."), dict(text=INTRO+"Art. 1. del presente accordo\nFine."),
])
def test_no_new_treaty_seam_without_paired_evidence(kw):
    assert not parsed(**kw)
