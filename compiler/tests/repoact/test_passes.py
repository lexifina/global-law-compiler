"""Layout passes (compiler/frontends/repoact/passes.py): one synthetic text per rule, with the byte
span of every provision checked against the bytes the rule names."""
import pytest

from compiler.frontends.repoact import adapter
from compiler.tests.repoact.test_repoact import rec, bundle, all_pass


def provs(text, name="t"):
    data = text.encode("utf-8")
    b, [(tid, st)] = bundle([(rec(name), data)])
    all_pass(b)
    A = adapter.as_text(data)
    out = []
    for n in b.rows("node"):
        if n["kind"] in ("provision", "furniture"):
            s0, e0 = n["segments"][0][1], n["segments"][0][2]
            out.append((n["kind"], A[s0:e0].decode("utf-8")))
    return out, st


def texts(out, kind="provision"):
    return [t for k, t in out if k == kind]


TR = ("YÖNETMELİK\nÖrnek Yönetmeliği\nBİRİNCİ BÖLÜM\nAmaç, Kapsam ve Tanımlar\nAmaç\n"
      "MADDE 1 – (1) Bu Yönetmeliğin amacı örnektir.\nDayanak\n"
      "MADDE 2 – (1) Bu Yönetmelik 1 sayılı Kanuna dayanılarak hazırlanmıştır.\n"
      "İKİNCİ BÖLÜM\nEsaslar\nBerat ve\nmühür\nMADDE 3 – (1) Müfettişlere mühür verilir.\n"
      "Ayrılmada\nyapılacak işlemler\nMADDE 4 – (1) Ayrılanlar beratı iade eder.\n"
      "Yürürlük\nMADDE 5 – (1) Bu Yönetmelik yayımı tarihinde yürürlüğe girer.\n")


def test_tr_heading_lines_join_their_madde_and_divisions_end_articles():
    out, st = provs(TR, "tr")
    p = texts(out)
    assert st["provisions"] == 5 and st["divisions"] == 2
    assert p[1].startswith("Dayanak\nMADDE 2") and p[1].endswith("hazırlanmıştır.")
    assert p[2].startswith("Berat ve\nmühür\nMADDE 3") and p[2].endswith("mühür verilir.")
    assert p[3].startswith("Ayrılmada\nyapılacak işlemler\nMADDE 4")
    assert not any("BÖLÜM" in x for x in p)


TRQ = ("YÖNETMELİK\nÖrnek Yönetmeliğinde Değişiklik\n"
       "MADDE 1 – Aynı Yönetmeliğin 5 inci maddesi aşağıdaki şekilde değiştirilmiştir.\n"
       "“MADDE 5 – (1) Sınıflar birinci sınıftan oluşur.”\n"
       "MADDE 2 – Aynı Yönetmeliğin 6 ncı maddesinin dördüncü fıkrası yürürlükten kaldırılmıştır.\n"
       "MADDE 3 – Aynı Yönetmeliğin 7 nci maddesi değiştirilmiştir.\n"
       "MADDE 4 – Bu Yönetmelik yayımı tarihinde yürürlüğe girer.\n")


def test_tr_quoted_madde_stays_in_amending_article_and_unquoted_ones_start():
    out, st = provs(TRQ, "trq")
    p = texts(out)
    assert st["provisions"] == 4
    assert "“MADDE 5" in p[0] and p[0].endswith("oluşur.”")
    assert p[1].startswith("MADDE 2") and p[2].startswith("MADDE 3") and p[3].startswith("MADDE 4")


def test_ocr_section_one_starts_first_section():
    t = ("AN ORDINANCE\n\nBE IT ORDAINED BY THE CITY COUNCIL OF THE CITY OF CHICAGO:\n\n"
         "SICCTION L That the Zoning Ordinance be amended as shown.\n\n"
         "SECTION 2. The map is attached and made a part hereof.\n\n"
         "SECTION 3. This ordinance takes effect after its passage.\n")
    out, st = provs(t, "chi")
    p = texts(out)
    assert st["provisions"] == 3 and st["preamble"] == 1
    assert p[0].startswith("SICCTION L That") and p[0].endswith("as shown.")
    assert p[1].startswith("SECTION 2.")


def test_signature_after_rule_is_closing_furniture():
    t = ("# مرسوم رقم 1\n\n## مادة 1\n\nيعين السيد مديرا.\n\n## مادة 2\n\nينشر هذا المرسوم ويبلغ حيث تدعو الحاجة.\n\n"
         "---\n\nبعبدا في 7 نيسان 2000\nالامضاء: اميل لحود\n")
    out, st = provs(t, "lb")
    p = texts(out)
    f = texts(out, "furniture")
    assert st["provisions"] == 2 and p[1].endswith("تدعو الحاجة.")
    assert f and f[-1].startswith("---") and f[-1].endswith("اميل لحود")


def test_contents_run_is_furniture_and_body_marker_is_the_provision():
    t = ("ΝΟΜΟΣ 1/2022\n\nΠΙΝΑΚΑΣ ΠΕΡΙΕΧΟΜΕΝΩΝ\nΆρθρο 1 Σκοπός\nΆρθρο 2 Ορισμοί\nΆρθρο 3 Έναρξη ισχύος\n\n"
         "Άρθρο 1\nΣκοπός\nΣκοπός του νόμου είναι η ρύθμιση.\n\nΆρθρο 2\nΟρισμοί\nΓια τον νόμο ισχύουν οι ορισμοί.\n\n"
         "Άρθρο 3\nΈναρξη ισχύος\nΗ ισχύς του νόμου αρχίζει από τη δημοσίευση.\n")
    out, st = provs(t, "gr")
    p = texts(out)
    f = texts(out, "furniture")
    assert st["provisions"] == 3
    assert f[0].startswith("ΠΙΝΑΚΑΣ ΠΕΡΙΕΧΟΜΕΝΩΝ") and "Έναρξη ισχύος" in f[0]
    assert p[0].startswith("Άρθρο 1\nΣκοπός\nΣκοπός του") and p[2].endswith("δημοσίευση.")


def test_lower_case_reference_line_is_not_an_article():
    t = ("ΝΟΜΟΣ 2/2022\n\nΆρθρο 1\nΤα μέλη ορίζονται κατά το\nάρθρο 175. Αν απουσιάζουν, αναπληρώνονται.\n\n"
         "Άρθρο 2\nΤο πρόστιμο επιβάλλεται.\n\nΆρθρο 3\nΗ ισχύς αρχίζει από τη δημοσίευση.\n")
    out, st = provs(t, "grr")
    p = texts(out)
    assert st["provisions"] == 3
    assert "άρθρο 175. Αν απουσιάζουν" in p[0] and p[1].startswith("Άρθρο 2")


def test_ordinal_articles_are_outer_and_numbered_articles_inside_them_are_words():
    t = ("ΝΟΜΟΣ 3/2025\n\nΆρθρο πρώτο\nΚυρώνεται η Σύμβαση, της οποίας το κείμενο έχει ως εξής:\n"
         "Άρθρο 1\nΣκοπός της Σύμβασης.\nΆρθρο 2\nΤα μέρη συνεργάζονται.\n\n"
         "Άρθρο δεύτερο\nΗ ισχύς του νόμου αρχίζει από τη δημοσίευση.\n")
    out, st = provs(t, "gro")
    p = texts(out)
    assert st["provisions"] == 2
    assert p[0].startswith("Άρθρο πρώτο") and "Άρθρο 2\nΤα μέρη" in p[0]
    assert p[1].startswith("Άρθρο δεύτερο")


def test_czech_article_printed_mid_line_starts_at_its_column():
    body = "".join("ČLÁNEK %d - Ustanovení\nText článku %d.\n" % (n, n) for n in range(1, 6))
    t = "Obecně závazná vyhláška\n\n" + body + "Konec textu. ČLÁNEK 6 - Účinnost\nTato vyhláška nabývá účinnosti.\n"
    out, st = provs(t, "cz")
    p = texts(out)
    assert st["provisions"] == 6
    assert p[4].endswith("Konec textu.") and p[5].startswith("ČLÁNEK 6 - Účinnost")


def test_numbered_sections_after_formula_over_several_lines():
    t = ("FISHERIES ACT\n\nIn exercise of the powers conferred the Minister\nhereby\nmakes\nthe\nfollowing\n"
         "Regulations -\nCitation.\n1.\nThese Regulations may be cited as the Example Regulations.\n"
         "Interpretation.\n2.\nIn these Regulations words have their meaning.\n"
         "Licence      3.   No person shall operate a farm without a licence.\n"
         "             [ 4. 1[The Director] may revoke a licence.\n")
    out, st = provs(t, "bn")
    p = texts(out)
    assert st["provisions"] == 4
    assert p[0].startswith("1.") and p[1].startswith("2.") and "[ 4. 1[The Director]" in p[3]


def test_numbered_needs_the_formula():
    t = ("A NOTE\n\n1. First line of a list.\n2. Second line.\n3. Third line.\n4. Fourth.\n")
    out, st = provs(t, "nof")
    assert st["provisions"] <= 1 or not any(x.startswith("1. First") for x in texts(out))


def test_whole_text_head_becomes_preamble():
    lines = ["15 Kasım 2007 PERŞEMBE", "KANUN", "Kabul Tarihi: 6/11/2007", "MADDE",
             "1 – Anlaşmanın onaylanması uygun bulunmuştur.", "MADDE 2 – Bu Kanun yayımı tarihinde yürürlüğe girer.",
             "MADDE 3 – Bu Kanun hükümlerini Bakanlar Kurulu yürütür."]
    ch = [dict(path=["text"], label_raw=None, context=[], a=0, b=len(lines))]
    out = adapter.PASSES.run(lines, ch, 0)
    assert [c["path"][0] for c in out] == ["pre", "art:1", "art:2", "art:3"]
    assert out[0]["b"] <= 3
