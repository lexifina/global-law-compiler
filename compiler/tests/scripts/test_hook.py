"""Grammar choice for the family adapters: fail closed on mixed, Latin or unknown text."""
from scripts import hook as H

CYR = "Члан 1 Овим законом уређује се систем јавних набавки у Републици Србији " * 2
LAT = "Član 1 Ovim zakonom uređuje se sistem javnih nabavki u Crnoj Gori i pravila " * 2
JA = "第一条 この法律は、国民の健康の保持に寄与することを目的とする。第二条 この法律において" * 2
KO = "제1조(목적) 이 법은 국민의 건강을 보호하고 증진하는 것을 목적으로 한다. 제2조(정의)" * 2


def test_one_language_without_sample():
    assert H.grammar_for(["ja"], "n:jp") == "ja-Jpan/1"
    assert H.grammar_for(["ko"], "l:kr-41-bucheon") == "ko-Kore/1"
    assert H.grammar_for(["ka"], "n:ge") == "ka-Geor/1"


def test_traditional_chinese_by_unit():
    assert H.grammar_for(["zh"], "n:tw") == "zh-Hant/1"
    assert H.grammar_for(["zh"], "n:mo") == "zh-Hant/1"
    assert H.grammar_for(["zh"], "s:cn-22") == "zh-Hans/1"


def test_latin_text_under_cyrillic_language_is_refused():
    assert H.grammar_for(["sr"], "n:me", LAT) is None
    assert H.grammar_for(["sr"], "n:rs", CYR) == "sr-Cyrl/1"


def test_script_share_counts_kana_and_hanja():
    assert H.grammar_for(["ja"], "n:jp", JA) == "ja-Jpan/1"
    assert H.grammar_for(["ko"], "n:kr", KO) == "ko-Kore/1"
    assert H.grammar_for(["ko"], "n:kr", JA) is None


def test_short_sample_abstains():
    assert H.grammar_for(["ru"], "n:ru", "Статья 1") is None


def test_mixed_or_unknown_languages():
    assert H.grammar_for(["en", "zh"], "n:hk") is None          # decide per file
    assert H.grammar_for(["en", "zh"], "n:hk", JA) == "zh-Hant/1"
    assert H.grammar_for(["ar", "fa"], "n:x") is None
    assert H.grammar_for(["my"], "n:mm") == "my-Mymr/1"
    assert H.grammar_for(["ta"], "n:lk") is None                 # no grammar yet
    assert H.grammar_for(["be"], "n:by") is None                 # Belarusian not mapped
    assert H.grammar_for([], None) is None


def test_designation_reads_heading_lines():
    assert H.designation("ja-Jpan/1", "### 第三条の二").label == "3_2"
    assert H.designation("ko-Kore/1", "**제5조의2(정의)**").label is not None
    assert H.designation(None, "第三条") is None
    assert H.designation("ja-Jpan/1", "   ") is None
    assert H.designation("ja-Jpan/1", "第十十条") is None        # malformed numeral abstains
