"""Extra line-initial marker sets for common.marker_screen.screen().

marker_screen.DEFAULT_MARKERS covers vi, pt/es, ko, ja/zh, en/fr "Article",
Cyrillic and Arabic/Persian.  The B1 verdicts of 16 Dec (07:00-08:10Z) show the
same collapse (one leaf holding later provision markers) in styles it does not
cover: CZ/SK "čl. 3", PL "§ 10" and "Rozdział 7", US "Sec. 2"/"SECTION 2"/"§ 2",
DE/AT "§ 5", NL/DK/SE "Artikel 4"/"§ 4", IT "Art. 3", RO "Articolul 3",
HU "3. §", TR "Madde 3"; zh, ko_annex, pl_res, es_disp, fr_div
(added 16 Dec from the 10:3xZ verdicts); and numbered paragraphs "1." (TJ, opt-in only: lists
look the same).

Interface (stable):
    SETS: dict[str, tuple[str, ...]]  named pattern sets
    markers_for(*names, default=True) -> tuple[str, ...]
        DEFAULT_MARKERS (unless default=False) + the named sets, in order,
        without duplicates.  Unknown names raise KeyError.
Use: screen(data, nodes, markers_for("cs", "pl")) before freezing a B1 sample;
then collapsed([f.marker for f in findings_in_one_node]) to keep only real
collapses (ascending distinct numbers).
"""
from __future__ import annotations

from .marker_screen import DEFAULT_MARKERS

_D = r"[0-9]+"
SETS: dict[str, tuple[str, ...]] = {
    # Czech / Slovak: "čl. 3", "Čl. 3", "Článok 3", "Článek 3"
    "cs": (r"(?:[čČ]l\.|Článek|Článok|ČLÁNEK|ČLÁNOK)\s*" + _D + r"[a-z]?(?=\s|\.|$)",),
    # Polish: "§ 10.", "Art. 5.", "Rozdział 7", "DZIAŁ II"
    "pl": (r"§\s*" + _D + r"[a-z]?\.(?=\s|$)",
           r"Art\.\s*" + _D + r"[a-z]?\.(?=\s|$)",
           r"(?:Rozdział|ROZDZIAŁ|Dział|DZIAŁ)\s+(?:" + _D + r"|[IVXLC]+)[a-z]?(?=\s|\.|$)"),
    # US / UK / common law: "Sec. 2.", "SECTION 2.", "Section 2.", "§ 2."
    "us": (r"(?:Sec\.|SEC\.|SECTION|Section)\s*" + _D + r"[A-Za-z]?(?:\.|:|\s*[-–—]|$)",
           r"§{1,2}\s*" + _D + r"[A-Za-z.\-]*(?:\.|\s)"),
    # German / Austrian / Nordic "§ 5" (no trailing dot required)
    "de": (r"§\s*" + _D + r"[a-z]?(?=\s|$)",
           r"(?:Artikel|Art\.)\s*" + _D + r"[a-z]?(?=\s|$)"),
    # Dutch / Danish / Swedish / Norwegian
    "nl": (r"(?:Artikel|ARTIKEL)\s+" + _D + r"[a-z]?(?=\s|\.|$)",),
    # Italian / Romanian
    "it": (r"(?:Art\.|Articolo|ARTICOLO|Articolul|ARTICOLUL)\s*" + _D + r"(?:-?bis|-?ter)?(?=\s|\.|$)",),
    # Hungarian "3. §"
    "hu": (_D + r"\.\s*§(?=\s|$)",),
    # Turkish "Madde 3", "MADDE 3 -"
    "tr": (r"(?:Madde|MADDE)\s+" + _D + r"(?=\s|$|[-–])",),
    # Added 16 Dec 10:5xZ from the B1 verdicts 07523ae4, be4b3751, b11e9cfb, 108de04f.
    # Chinese article with no space after it ("第十五条国家...") and division headings
    # "第四章" / "第二节" / "第一编" (CN land-prov-2: 第十五条 inside art. 13, 第四章 inside art. 18).
    "zh": (r"第[0-9０-９一二三四五六七八九十百千零〇]+条(?:之[一二三四五六七八九十]+)?",
           r"第[0-9０-９一二三四五六七八九十百千零〇]+(?:编|分编|章|节)(?=\s|　|$)"),
    # Korean appended tables and forms: "[별표 1]", "별표 2", "[별지 제3호서식]" (KR repo-act).
    "ko_annex": (r"\[?\s*별\s*(?:표|지)\s*(?:제\s*)?[0-9]+(?:의\s*[0-9]+)?",),
    # Polish resolutions opening a new act inside a §: "UCHWAŁA NR 12/2019" (PL land-act).
    "pl_res": (r"(?:UCHWAŁA|Uchwała|ZARZĄDZENIE|Zarządzenie|ROZPORZĄDZENIE|OBWIESZCZENIE)\s+(?:NR|Nr|nr)\.?\s*[0-9IVXLC]+",),
    # Spanish final provisions: "Disposición adicional primera", "DISPOSICIÓN FINAL ÚNICA"
    # (ES land-act: inside "Artículo único").  Ordinal words give marker_number() None,
    # so collapsed() skips them: count these findings directly.
    "es_disp": (r"(?:Disposición|DISPOSICIÓN|Disposicion|DISPOSICION)\s+(?:adicional|transitoria|derogatoria|final|ADICIONAL|TRANSITORIA|DEROGATORIA|FINAL)(?=\s|\.|$)",),
    # French / Belgian (fr, nl) divisions and annexes on their own line: "CHAPITRE II",
    # "TITRE IV", "Annexe 2", "BIJLAGE I" (BE p9-lang: chapter / annex boundaries).
    "fr_div": (r"(?:CHAPITRE|Chapitre|TITRE|Titre|ANNEXE|Annexe|BIJLAGE|Bijlage|HOOFDSTUK|Hoofdstuk)\s+(?:[0-9]+|[IVXLC]+|unique|UNIQUE)(?:er|re)?\.?(?:\s*[.:–-].{0,80})?$",),
    # Numbered paragraphs "1." "2." (opt-in: ordinary lists match too)
    "num": (_D + r"\.(?=\s+\S)",),
}


def markers_for(*names: str, default: bool = True) -> tuple[str, ...]:
    out: list[str] = list(DEFAULT_MARKERS) if default else []
    for n in names:
        for p in SETS[n]:
            if p not in out:
                out.append(p)
    return tuple(out)
