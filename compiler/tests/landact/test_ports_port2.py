"""PORT2 (18 Dec 2026): land-act rules proven on MK (me/mk/sk home) switched on for BA, CZ, AL by ports.PORTS."""
import os

os.environ.setdefault("GLC_LANDACT_KEYS", "ref")

from compiler.frontends.landact import ports  # noqa: E402

BA = """# ODLUKA o radnom vremenu

## Član 1.

Ovom odlukom utvrđuje se radno vrijeme.

III NADZOR

## Član 2.

Nadzor nad provođenjem ove odluke vrši nadležna inspekcija.

## Član 3.

Ova odluka stupa na snagu osmog dana od dana objavljivanja.

Broj: 01-02-123/24
Zenica, 12. 3. 2024. godine
PREDSJEDAVAJUĆI
Ivo Ivić, s.r.
"""


def _rows(unit, text):
    from landact.test_adapter import bundle, rec
    b, _ = bundle([(rec("acts/odluka/2024/1", unit=unit, path="acts/odluka/2024/1.md"), text.encode("utf-8"))])
    return list(b.rows("node")), text.encode("utf-8")


def _texts(rows, data, kind):
    return [data[n["segments"][0][1]:n["segments"][-1][2]].decode("utf-8") for n in rows if n["kind"] == kind]


def test_accepted_and_home_countries_not_listed():
    # R2: accepted land-act pairs (BI NO DM NI MK) keep their trees; home countries need no listing
    for rule, ccs in ports.PORTS.items():
        assert not ccs & {"bi", "no", "dm", "ni", "mk", "me", "sk"}, rule
    assert ports.on("cap", "me", ("me", "mk", "sk")) and not ports.on("sign", "hr", ("me", "sk", "mk"))


def test_ba_division_title_and_signoff_leave_the_articles():
    rows, data = _rows("l:ba-zenica", BA)
    provs = _texts(rows, data, "provision")
    assert not any("III NADZOR" in t for t in provs)
    assert not any("Ivo Ivić" in t or "Broj: 01-02-123/24" in t for t in provs)
    assert any(t.strip().startswith("III NADZOR") for t in _texts(rows, data, "heading"))


def test_unlisted_country_keeps_old_reading():
    rows, data = _rows("l:hr-test", BA)
    provs = _texts(rows, data, "provision")
    assert any("Ivo Ivić" in t for t in provs)


HR = """# ODLUKA o cijeni grobljanskih usluga

## Članak 5.

Naknada za korištenje vode i struje 15,00

## Članak 6.

Cijena ekshumacije određuje se u iznosu od
1.000,00 eura.

## Članak 7.

Stupanjem na snagu ove Odluke prestaje važiti
Odluka o cijeni grobljanskih usluga.
"""


def test_hr_sentence_line_after_label_is_text_not_caption():
    rows, data = _rows("l:hr-tuhelj", HR)
    assert not any("Cijena ekshumacije" in t for t in _texts(rows, data, "heading"))
    assert any("Cijena ekshumacije" in t for t in _texts(rows, data, "provision"))
