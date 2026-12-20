"""Cases for the cycle-12 grammars: Myanmar, Lao, Khmer, Nepali, Hindi, Bengali, Mongolian, Amharic.
Positives read the printed designation exactly; the None cases must abstain."""
import pytest
from scripts import labels as L
from scripts import hook as H

CASES = [
    ("ko-Kore/1", "\ubd80 \uce59 (2009. 12. 28. \uc870\ub840 \uc81c1034\ud638)", "carried", "suppl", "1034"),
    ("ko-Kore/1", "\ubd80\uce59 (\uc870\ub840 \uc81c2406\ud638, 2026. 6. 29.)", "carried", "suppl", "2406"),
    ("my-Mymr/1", "\u1015\u102f\u1012\u103a\u1019 \u1042\u1048", "provision", "sec", "28"),
    ("my-Mymr/1", "\u1021\u1001\u1014\u103a\u1038(\u1041\u1044)", "division", "chp", "14"),
    ("lo-Laoo/1", "\u0ea1\u0eb2\u0e94\u0e95\u0eb2 31.", "provision", "art", "31"),
    ("lo-Laoo/1", "\u0ea1\u0eb2\u0e94\u0e95\u0eb2 12 (\u0ec3\u0edd\u0ec8)", "provision", "art", "12"),
    ("lo-Laoo/1", "\u0ea1\u0eb2\u0e94\u0e95\u0eb2 8 (\u0e9b\u0eb1\u0e9a\u0e9b\u0eb8\u0e87)", "provision", "art", "8"),
    ("lo-Laoo/1", "\u0ea1\u0eb2\u0e94\u0e95\u0eb2 59\u0eae\u0eb9\u0e9a\u0e81\u0eb2\u0e99", "provision", "art", "59"),
    ("lo-Laoo/1", "\u0ea1\u0eb2\u0e94\u0e95\u0eb2 \u0e8a\u0eb2\u0ea7\u0eaa\u0eb5\u0ec8", "provision", "art", "24"),
    ("lo-Laoo/1", "\u0ea1\u0eb2\u0e94\u0e95\u0eb2 \u0eaa\u0eb2\u0ea1\u0eaa\u0eb4\u0e9a\u0eab\u0ebb\u0e81", "provision", "art", "36"),
    ("lo-Laoo/1", "\u0ea1\u0eb2\u0e94\u0e95\u0eb2 \u0eaa\u0eb2\u0ea1\u0eaa\u0eb4\u0e9a\u0ec0\u0ead\u0eb1\u0e94", "provision", "art", "31"),
    ("lo-Laoo/1", "\u0ea1\u0eb2\u0e94\u0e95\u0eb2 \u0eaa\u0eb4\u0e9a", "provision", "art", "10"),
    ("lo-Laoo/1", "\u0ea1\u0eb2\u0e94\u0e95\u0eb2 \u0edc\u0eb6\u0ec8\u0e87", "provision", "art", "1"),
    ("lo-Laoo/1", "\u0ea1\u0eb2\u0e94\u0e95\u0eb2 \u0eaa\u0eb4\u0e9a\u0ec0\u0e88\u0eb1\u0e94", "provision", "art", "17"),
    ("lo-Laoo/1", "\u0ea1\u0eb2\u0e94\u0e95\u0eb2 \u0eaa\u0eb5\u0ec8\u0eaa\u0eb4\u0e9a\u0ec0\u0e88\u0eb1\u0e94", "provision", "art", "47"),
    ("lo-Laoo/1", "\u0ea1\u0eb2\u0e94\u0e95\u0eb2 \u0edc\u0eb6\u0ec8\u0e87\u0eae\u0ec9\u0ead\u0e8d\u0e8a\u0eb2\u0ea7", "provision", "art", "120"),
    ("lo-Laoo/1", "\u0ea1\u0eb2\u0e94\u0e95\u0eb2 \u0edc\u0eb6\u0ec8\u0e87\u0eae\u0ec9\u0ead\u0e8d\u0eab\u0ec9\u0eb2", "provision", "art", "105"),
    ("lo-Laoo/1", "\u0edd\u0ea7\u0e94\u0e97\u0eb5 VII", "division", "chp", "vii"),
    ("km-Khmr/1", "\u1798\u17b6\u178f\u17d2\u179a\u17b6 \u17e3\u17e7\u17e3.-", "provision", "art", "373"),
    ("km-Khmr/1", "\u1798\u17b6\u178f\u17d2\u179a\u17b6 \u17e1\u17e4\u17e2.- \u1790\u17d2\u1798\u17b8", "provision", "art", "142"),
    ("km-Khmr/1", "\u1795\u17d2\u1793\u17c2\u1780\u1791\u17b8 \u17e5", "division", "div", "5"),
    ("ne-Deva/1", "\u0926\u092b\u093e \u0967\u0966\u0915.", "provision", "sec", "10%E0%A4%95"),
    ("ne-Deva/1", "\u0927\u093e\u0930\u093e \u0968\u096d\u0968", "provision", "art", "272"),
    ("mn-Cyrl/1", "65\u00b2 \u0434\u0443\u0433\u0430\u0430\u0440 \u0437\u04af\u0439\u043b", "provision", "art", "65_2"),
    ("mn-Cyrl/1", "156\u00b9\u0434\u04af\u0433\u044d\u044d\u0440 \u0437\u04af\u0439\u043b", "provision", "art", "156_1"),
    ("mn-Cyrl/1", "\u0410\u0420\u0412\u0410\u041d \u0414\u04e8\u0420\u04e8\u0412\u0414\u04ae\u0413\u042d\u042d\u0420 \u0411\u04ae\u041b\u042d\u0413", "division", "chp", "14"),
    ("mn-Cyrl/1", "\u0425\u041e\u0420\u0418\u041d \u0417\u0423\u0420\u0413\u0410\u0414\u0423\u0413\u0410\u0410\u0420 \u0411\u04ae\u041b\u042d\u0413", "division", "chp", "26"),
    ("am-Ethi/1", "\u12a0\u1295\u1240\u133d 6\u1363", "provision", "art", "6"),
    ("am-Ethi/1", "\u12a0\u1295\u1240\u133d \u1379:", "provision", "art", "80"),
    ("am-Ethi/1", "\u121d\u12d5\u122b\u134d \u136b", "division", "chp", "3"),
]

NONE = [
    ("my-Mymr/1", "\u1015\u102f\u1012\u103a\u1019 \u1041\u101d"),            # letter wa, not digit zero: abstain
    ("lo-Laoo/1", "\u0ea1\u0eb2\u0e94\u0e95\u0eb2 \u0eaa\u0ead\u0e87\u0eaa\u0eb4\u0e9a"),         # 20 is always the word for twenty
    ("lo-Laoo/1", "\u0ea1\u0eb2\u0e94\u0e95\u0eb2 \u0eaa\u0eb4\u0e9a\u0edc\u0eb6\u0ec8\u0e87"),         # 11 is ten + one-after-ten
    ("lo-Laoo/1", "\u0ea1\u0eb2\u0e94\u0e95\u0eb2 \u0e8a\u0eb2\u0ea7\u0eaa\u0eb5\u0ec8\u0e82\u0ecd\u0ec9\u0e81\u0eb3\u0e99\u0ebb\u0e94"),    # number word glued to the title: ambiguous
    ("lo-Laoo/1", "\u0e9e\u0eb2\u0e81 4"),               # part needs the ordinal marker
    ("km-Khmr/1", "\u1787\u17c6\u1796\u17bc\u1780\u1791\u17c6"),
    ("mn-Cyrl/1", "\u0410\u0420\u0412\u0410\u041d \u0414\u04e8\u0420\u04e8\u0412\u0414\u04ae\u0413\u042d\u042d\u0420 \u0411Y\u041b\u042d\u0413"),   # Latin Y inside a Cyrillic word
]


@pytest.mark.parametrize("gid,raw,kind,step,label", CASES)
def test_label(gid, raw, kind, step, label):
    r = L.parse(gid, raw)
    assert r is not None and (r.kind, r.step, r.label) == (kind, step, label)


@pytest.mark.parametrize("gid,raw", NONE)
def test_none(gid, raw):
    assert L.parse(gid, raw) is None


def test_languages_mapped():
    for lg, gid in (("my", "my-Mymr/1"), ("lo", "lo-Laoo/1"), ("km", "km-Khmr/1"), ("ne", "ne-Deva/1"),
                    ("hi", "hi-Deva/1"), ("bn", "bn-Beng/1"), ("mn", "mn-Cyrl/1"), ("am", "am-Ethi/1")):
        assert H.LANG[lg][0] == gid and gid in L.GRAMMARS


def test_body_reference_caveat():
    # A cross-reference at the start of a body line also reads: designation() does not test
    # whether a line is a heading, so the caller passes heading lines only (P9_TAGS.md).
    assert L.parse("ne-Deva/1", "\u0926\u092b\u093e \u096a \u0915\u094b \u0909\u092a\u0926\u092b\u093e (\u0968)").label == "4"
    assert H.designation("ne-Deva/1", "## \u0926\u092b\u093e \u096a").label == "4"


def test_bengali_title_citing_a_section_abstains():
    assert L.parse("bn-Beng/1", "\u09a7\u09be\u09b0\u09be \u09ec\u09ed \u09b2\u0999\u09cd\u0998\u09a8\u09c7\u09b0 \u09a6\u09a3\u09cd\u09a1") is None
    assert L.parse("bn-Beng/1", "\u09a7\u09be\u09b0\u09be \u09e8\u09e8\u09e7 \u098f\u09b0 \u0989\u09aa-\u09a7\u09be\u09b0\u09be (\u09ed) \u098f\u09b0 \u09ac\u09bf\u09a7\u09be\u09a8") is None
    assert L.parse("bn-Beng/1", "\u09a7\u09be\u09b0\u09be \u09ec\u09ed").label == "67"
    assert L.parse("bn-Beng/1", "\u09a7\u09be\u09b0\u09be \u09ec\u09ed\u0964 \u09b8\u0982\u099c\u09cd\u099e\u09be").label == "67"


def test_bengali_lead_number():
    assert H.lead_designation("bn-Beng/1", "\u09ea\u09e7\u09f7 (\u09e7) \u0995\u09cb\u09ae\u09cd\u09aa\u09be\u09a8\u09c0").label == "41"
    assert H.lead_designation("bn-Beng/1", "\u09eb\u09ed\u0964 \u098f\u0987 \u0986\u0987\u09a8\u09c7\u09b0").label == "57"
    assert H.lead_designation("bn-Beng/1", "[^88][\u09e8\u09ed\u0964 (\u09e7) \u09ac\u09bf\u09b6\u09cd\u09ac\u09ac\u09bf\u09a6\u09cd\u09af\u09be\u09b2\u09af\u09bc\u09c7").label == "27"
    assert H.lead_designation("bn-Beng/1", "\u09ea\u09e7\u0995\u0964 x").label == "41%E0%A6%95"
    assert H.lead_designation("bn-Beng/1", "(\u09e7) \u0995\u09cb\u09ae\u09cd\u09aa\u09be\u09a8\u09c0") is None
    assert H.lead_designation("bn-Beng/1", "\u09ea\u09e7 \u099c\u09a8 \u09b8\u09a6\u09b8\u09cd\u09af") is None      # no danda: a count, not a number
    assert H.lead_designation("hi-Deva/1", "\u09ea\u09e7\u09f7 x") is None             # other grammars: no lead reader
