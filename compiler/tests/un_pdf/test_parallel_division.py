from compiler.frontends.un_pdf import adapter


def test_parallel_division_and_following_left_heads():
    for div, art in (("CHAPTER II", "ARTICLE"), ("CHAPITRE II", "ARTICLE"),
                     ("CAPÍTULO II", "ARTÍCULO"), ("CAPITULO II", "ARTICULO")):
        rows = ["ARTICLE 1", "Scope.", div.ljust(67) + "ARTICLE 5", "TITLE".ljust(52) + "Conditions",
                "ARTICLE 2".ljust(52) + "The parties shall", "First.".ljust(52) + "agree to",
                "ARTICLE 3".ljust(52) + "the following", "Second.".ljust(52) + "terms."]
        rows += [f"ARTICLE {i}\nPlain text." for i in range(4, 12)]
        data = "\n".join(rows).replace("ARTICLE", art).encode()
        parts = adapter.plan(data, [(1, 0, len(data))])
        for token in ((art + " 5").encode(), b"agree to", b"terms.", (art + " 4").encode()):
            pos = data.index(token)
            owner, = [k for k, s, e, _, _ in parts if s <= pos < e]
            assert owner == ("provision" if token.endswith(b" 4") else "unparsed")
