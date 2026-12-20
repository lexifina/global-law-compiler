"""F15 (18 Dec 2026): repository provisions classes behind V8's 5beac4d8 verdicts (IS BD IL MN AX) and F15's own sample.
Pure-function checks of the readers in compiler/frontends/repo_prov/folder.py and adapter.py."""
import re

from compiler.frontends.repo_prov import folder as F


def test_ax_field_lines_and_annex_kind():
    rx = F.FIELD_LINES["2:ax"]
    assert rx.match("Kapitel: 1 kap. Inledande bestämmelser")
    assert rx.match("Avdelning: DEL III GRUNDSKOLAN") and rx.match("Rubrik: Allmänt stadgande")
    assert not rx.match("Kapitlet gäller inte")
    c = dict(path=["bilaga:2"], file="x/bilaga-02.md")
    assert F._kind_of(c, "2:ax") == "annex"
    assert F._kind_of(c, "n:is") != "annex" or F._kind(c["path"]) == "annex"


def test_name_order_numbers_not_strings():
    order = ["a/rubrik.md", "a/kap-01-paragraf-001.md", "a/kap-01-paragraf-010.md", "a/kap-01-paragraf-002.md",
             "a/section-108A.md", "a/section-108.md", "a/סעיף-013-א.md", "a/סעיף-013.md"]
    out = F._name_order(order)
    assert out[0] == "a/rubrik.md"
    assert out.index("a/kap-01-paragraf-002.md") < out.index("a/kap-01-paragraf-010.md")
    assert out.index("a/section-108.md") < out.index("a/section-108A.md")
    assert out.index("a/סעיף-013.md") < out.index("a/סעיף-013-א.md")


def test_bd_next_sections_bengali_ranges_and_operands():
    c = dict(path=["sec:9"], file="x/section-9.md")
    lines = ["# রেজল্যুশনের উদ্দেশ্য", "৯। (১) বাংলাদেশ ব্যাংক", "(ক) কিছু", "# রেজল্যুশনের নীতি", "‌১০। রেজল্যুশন প্রক্রিয়ায়"]
    assert F._bd_next_sections(lines, 0, c) == [(4, (10, ""))]
    c = dict(path=["sec:7"], file="x/section-7.md")
    lines = ["# Power", "7. The Commissioner may-", "(a) suspend", "# [Repealed]", "8-10. [Repealed by section 24(2).]"]
    assert F._bd_next_sections(lines, 0, c) == [(4, (8, "-10"))]
    c = dict(path=["sec:4"], file="x/section-4.md")
    lines = ["# সংশোধন", "৪। উক্ত আইনের ধারা ৭ এর পরিবর্তে নিম্নরূপ ধারা প্রতিস্থাপিত হইবে, যথাঃ—", "“৭। সরকারি", "৭ক। ব্যক্তি"]
    assert F._bd_next_sections(lines, 0, c) is None


def test_il_next_sections_and_schedule():
    lines = ["# סעיף 31א: פיצויים לדוגמה", "(א) טקסט", "32. ביטול עסקה", "טקסט", "פרק ז': הוראות שונות",
             "33. החוק מחייב", "טקסט", "תוספת ראשונה", "1. פריט", "תוספת שניה", "1. פריט"]
    hits, sched = F._il_next_sections(lines, 0, "x/סעיף-031-א.md")
    assert [k for k, _ in hits] == [2, 5] and sched == [7, 9]
    assert F._il_head("פרק ז': הוראות שונות") and not F._il_head("פרק זה יחול על")
    assert F._il_next_sections(["# סעיף 2: x", "(א) נוסח:", "“3. טקסט”"], 0, "x/סעיף-002.md") == (None, None)


def test_mn_patterns():
    assert F._mn_chapter("ТАВДУГААР БYЛЭГ") and F._mn_chapter("ДӨЧИН ТАВДУГААР БҮЛЭГ") and F._mn_chapter("I ХЭСЭГ")
    assert F._mn_chapter("Хоёрдугаар дэд бүлэг") and not F._mn_chapter("Энэ бүлэгт заасан")
    assert F.MN_ART.match("2З дугаар зүйл. Төрийн") and F.MN_ART.match("2 дугаар зүйлЭнэ хуулийг")
    assert not F.MN_ART.match("8 дугаар зүйлийн 5 дахь заалт")
    assert F.SIGNER["n:mn"].match("МОНГОЛ УЛСЫН ИХ ХУРЛЫН ДАРГАЦ.НЯМДОРЖ")
    lines = ["22 дугаар зүйл. Төрийн дуулал", "текст", "ДОЛДУГААР БҮЛЭГ", "Бусад зүйл", "2З дугаар зүйл. Бэлгэ тэмдэг", "текст"]
    assert F._mn_next_articles(lines, 0, "x/zuil-22.md") == [(4, (23, ""))]
    assert F._mn_block(lines, 4) == 2


def test_is_articles_annexes_transitional_and_seal():
    lines = ["# 62. gr.", "", "…", "", "[63. gr.", "", "Ákvæði 1. mgr.", "", "[64. gr. a.", "texti"]
    assert F._is_next_articles(lines, 0, dict(path=["art:62"])) == [(4, (63, "")), (8, (64, "a"))]
    assert F._is_label((64, "a")) == "64. gr. a" and F._is_label((63, "")) == "63."
    assert F._is_next_articles(["# 4. gr.", "Eftirfarandi breytingar verða, svohljóðandi:", "[5. gr. Nýtt."], 0,
                               dict(path=["art:4"])) is None
    assert F.IS_TRANS.match("## Ákvæði til bráðabirgða.") and F.IS_TRANS.match("[Ákvæði til bráðabirgða. …]")
    assert not F.IS_TRANS.match("Ákvæði til bráðabirgða, sbr. forsetaúrskurð nr. 115/2020, fellur brott.")
    A = "# 3. gr.\n\nTexti greinarinnar.\n\nMeira.\n\n## Fylgiskjal.\n\n# 1. gr.\n".encode()
    assert F._is_annex_lines(A) == [A.index(b"## Fylgiskjal")]
    A = "Lög þessi öðlast þegar gildi.\nÓlafur Ragnar Grímsson.\n(L. S.)\nEygló Harðardóttir.\nA deild - Útgáfud.: 3. júní 2014\n".encode()
    assert F._is_seal_start(A) == A.index("Ólafur".encode())
    assert F._is_chapter("## I. KAFLIBreyting á lögum") and F._is_chapter("## II. kafli. …")
    assert F._is_chapter("## I. HLUTI SAMEIGINLEGAR REGLUR")
