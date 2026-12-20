"""Default commencement periods and day counting differ by jurisdiction (EXP-30235/30236).

All of these exclude the first day, yet the wording fixes the offset differently:
- KO 법령공포법 제13조 「…공포한 날부터 20일이 경과함으로써 효력을 발생한다」 with
  민법 제157조 「기간의 초일은 산입하지 아니한다」: 「N일이 경과한 날부터 시행」 = +N+1
  (held: decree 24/24, 법률 61/64).
- TW 中央法規標準法 第13條 「…自公布或發布之日起算至第三日起發生效力」: +2 (3,835/3,835).
- ES Código Civil art. 2.1 «…a los veinte días de su completa publicación…»: +20
  (held: 54/65 leyes, 93/107 reales decretos).
- AR CCyC art. 5 «…rigen después del octavo día de su publicación oficial…»: +9
  (5,563/6,664 leyes); before Ley 16.504 (1964) the held rows are +1.
- TH มาตรา ๒ «…เมื่อพ้นกำหนด N วันนับแต่วันประกาศ…»: +N (175/179).
- PE Constitución art. 109 «…desde el día siguiente de su publicación…»: +1 (267/296).
- CL Código Civil art. 7 «…desde la fecha de éste…será obligatoria»: +0 (2,005/2,314).
- BR LINDB (Decreto-Lei 4.657/1942) art. 1 «…começa a vigorar em todo o país quarenta e
  cinco dias depois de oficialmente publicada»: +45 (statute case; no held data).
- IT Preleggi art. 10 «…nel decimoquinto giorno successivo a quello della loro
  pubblicazione…»: +15 (statute case; no held data).
- MX Código Civil Federal art. 3 (default after publication; unread officially): held DOF
  publicacion-dof-2006-02-03 in force 2006-02-06 (+3); «al día siguiente» clauses +1.
- CO Ley 4 de 1913 art. 52 (from promulgation, +0 unless stated); held ley-689-2001 states
  two months: 2001-08-31 -> 2001-10-31 (calendar months, not 60 days).
- FR Code civil art. 1 (Ordonnance 2004-164, from 2004-06-01) «…entrent en vigueur à la
  date qu'ils fixent ou, à défaut, le lendemain de leur publication…»: +1 after the reform,
  +0 in the held rows before it (Loi 88.5% of 1,633; after 78.5% of 1,025). A default table
  needs valid_from per rule (EXP-30237).
- FR held: the Journal officiel commit carries In-force = publication day (2026-11-03); the
  commencement is the next day (2026-11-04). A reader must not take the publication commit's
  In-force trailer as commencement (FLAG-30137).
A shared date reader with one global N or N+1 rule is wrong for most of these.
「…부터 적용한다」 states application, not force: it is applies_from, never valid_from.
"""
import datetime
import importlib

import pytest

# (jurisdiction, wording, N, published, expected in force); held or statute cases
CASES = [
    ("kr", "elapsed_days", 20, "2020-10-16", "2020-11-06"),  # 공포 후 20일이 경과한 날
    ("kr", "elapsed_days", 30, "2024-01-02", "2024-02-02"),
    ("tw", "promulgation_day", 0, "2008-08-06", "2008-08-08"),  # 第13條 third day
    ("es", "a_los_n_dias", 20, "2015-10-02", "2015-10-22"),  # Ley 39/2015 style
    ("ar", "default", 0, "2021-06-04", "2021-06-13"),        # CCyC art. 5 (+9)
    ("ar", "from_publication_day", 0, "2021-06-04", "2021-06-04"),  # clause overrides (ley-27631)
    ("th", "after_n_days", 90, "2019-05-27", "2019-08-25"),  # พ้นกำหนด 90 วัน
    ("th", "day_after", 0, "2019-05-27", "2019-05-28"),      # วันถัดจากวันประกาศ
    ("pe", "default", 0, "2020-03-15", "2020-03-16"),        # Const. art. 109
    ("cl", "default", 0, "2020-03-15", "2020-03-15"),        # CC art. 7
    ("br", "default", 0, "2020-01-02", "2020-02-16"),        # LINDB art. 1 (+45)
    ("it", "default", 0, "2020-01-02", "2020-01-17"),        # Preleggi art. 10 (+15)
    ("mx", "default", 0, "2006-02-03", "2006-02-06"),        # CCF art. 3 (+3)
    ("mx", "day_after", 0, "2001-01-12", "2001-01-13"),      # al dia siguiente
    ("fr", "default", 0, "2026-11-03", "2026-11-04"),        # CC art. 1 after 2004-06-01
    ("co", "from_promulgation", 0, "2001-01-05", "2001-01-05"),  # Ley 4/1913 art. 52
    ("de", "default", 0, "2018-12-20", "2019-01-03"),        # GG Art. 82(2) (+14)
]

OFFSET = {  # the literature-side reference table
    ("kr", "elapsed_days"): lambda n: n + 1,
    ("tw", "promulgation_day"): lambda n: 2,
    ("es", "a_los_n_dias"): lambda n: n,
    ("ar", "default"): lambda n: 9,
    ("ar", "from_publication_day"): lambda n: 0,
    ("th", "after_n_days"): lambda n: n,
    ("th", "day_after"): lambda n: 1,
    ("pe", "default"): lambda n: 1,
    ("cl", "default"): lambda n: 0,
    ("br", "default"): lambda n: 45,
    ("it", "default"): lambda n: 15,
    ("mx", "default"): lambda n: 3,
    ("mx", "day_after"): lambda n: 1,
    ("fr", "default"): lambda n: 1,
    ("co", "from_promulgation"): lambda n: 0,
    ("de", "default"): lambda n: 14,
}


def _ref(j, w, n, pub):
    d = datetime.date.fromisoformat(pub)
    return (d + datetime.timedelta(days=OFFSET[(j, w)](n))).isoformat()


@pytest.mark.parametrize("j,w,n,pub,exp", CASES)
def test_reference_table_reproduces_held_cases(j, w, n, pub, exp):
    assert _ref(j, w, n, pub) == exp


def test_no_single_global_rule():
    # the same N=20 gives different days in KO and ES
    assert _ref("kr", "elapsed_days", 20, "2020-10-16") != _ref("es", "a_los_n_dias", 20, "2020-10-16")


def _mod():
    try:
        return importlib.import_module("compiler.frontends.repo_prov.commencement")
    except ModuleNotFoundError:
        return None


@pytest.mark.parametrize("j,w,n,pub,exp", CASES)
def test_date_function_if_present(j, w, n, pub, exp):
    mod = _mod()
    fn = getattr(mod, "in_force_date", None) if mod else None
    if fn is None:
        pytest.skip("repo_prov.commencement computes no date (correct today; EXP-30235)")
    assert fn(jurisdiction=j, wording=w, n=n, published=pub) == exp


KO_SPLIT = ("제1조(시행일) 이 영은 공포한 날부터 시행한다. 다만, 제3조의 개정규정은 "
            "공포 후 6개월이 경과한 날부터 시행한다.")
KO_APPLY = ("제1조(시행일) 이 영은 공포한 날부터 시행한다. 다만, 제5조의 개정규정은 "
            "2020년 1월 1일부터 적용한다.")
KO_PLAIN = "제1조(시행일) 이 영은 공포 후 20일이 경과한 날부터 시행한다."


def test_mark_split_force_proviso():
    mod = _mod()
    if mod is None or not hasattr(mod, "mark"):
        pytest.skip("no commencement.mark")
    assert mod.mark(KO_SPLIT, "ko")["parts_unstated"] is True


def test_mark_application_proviso_is_not_force():
    mod = _mod()
    if mod is None or not hasattr(mod, "mark"):
        pytest.skip("no commencement.mark")
    assert mod.mark(KO_APPLY, "ko")["parts_unstated"] is False
    assert mod.mark(KO_PLAIN, "ko")["parts_unstated"] is False


def _add_months(d, m):
    import calendar
    y, mo = divmod(d.month - 1 + m, 12)
    y += d.year
    mo += 1
    return datetime.date(y, mo, min(d.day, calendar.monthrange(y, mo)[1]))


def test_co_stated_months_are_calendar_months():
    pub = datetime.date(2001, 8, 31)  # held ley-689-2001
    assert _add_months(pub, 2).isoformat() == "2001-10-31"
    assert (pub + datetime.timedelta(days=60)).isoformat() != "2001-10-31"


# FR default by period: (valid_from, offset); Ordonnance 2004-164 changed art. 1 on 2004-06-01
FR_DEFAULT = [("1804-03-15", 0), ("2004-06-01", 1)]


def _fr_default(pub):
    off = [o for vf, o in FR_DEFAULT if vf <= pub][-1]
    return (datetime.date.fromisoformat(pub) + datetime.timedelta(days=off)).isoformat()


def test_fr_default_needs_valid_from_per_rule():
    assert _fr_default("2003-05-10") == "2003-05-10"
    assert _fr_default("2026-11-03") == "2026-11-04"
    assert _fr_default("2004-05-31") != _ref("fr", "default", 0, "2004-05-31")


def test_clause_beats_default():
    assert _ref("ar", "from_publication_day", 0, "2021-06-04") != _ref("ar", "default", 0, "2021-06-04")
    pub = datetime.date(2001, 8, 31)
    assert _ref("co", "from_promulgation", 0, "2001-08-31") == "2001-08-31"
    assert _add_months(pub, 2).isoformat() != _ref("co", "from_promulgation", 0, "2001-08-31")


def _commencement(commits):
    """Reference: the earliest In-force among commits that are not the Journal officiel publication."""
    dates = []
    for trailers in commits:
        t = dict(trailers)
        if t.get("Kind") == "journal-officiel":
            continue
        if "In-force" in t:
            dates.append(t["In-force"])
    return min(dates) if dates else None


FR_COMMITS = [
    [("In-force", "2026-11-03"), ("Kind", "journal-officiel")],  # JO commit 072e956e
    [("In-force", "2026-11-04")],                                 # textes commit b77abe0c
]


def test_publication_commit_is_not_commencement():
    assert _commencement(FR_COMMITS) == "2026-11-04"


def test_fr_reader_if_present():
    try:
        mod = importlib.import_module("compiler.frontends.fr_git.versions")
    except ModuleNotFoundError:
        pytest.skip("no FR version reader on main (FLAG-30137)")
    fn = getattr(mod, "commencement", None)
    if fn is None:
        pytest.skip("FR reader has no commencement()")
    assert fn(FR_COMMITS) == "2026-11-04"


# EXP-30239 (DE, germany-law HEAD 40fdecbb): gazette commits carry the issue day
# in In-Kraft / In-force; GG Art. 82(2): "mit dem vierzehnten Tage nach Ablauf des
# Tages ..., an dem das Bundesgesetzblatt ausgegeben worden ist".
DE_GAZETTE_ART = ("Verkündung im Bundesgesetzblatt", "Verkündungs-/Amtsblatt", "Verkündungsblatt")


def _de_commencement(commits):
    """Reference: earliest In-force among non-gazette commits; a publisher fallback is unknown."""
    dates = []
    for trailers in commits:
        t = dict(trailers)
        if t.get("Art", "").startswith(DE_GAZETTE_ART):
            continue
        if "nicht ermittelt" in t.get("In-Kraft-Quelle", ""):
            continue
        if "In-force" in t:
            dates.append(t["In-force"])
    return min(dates) if dates else None


DE_COMMITS = [
    [("In-Kraft", "2018-12-20"), ("Verkuendet", "2018-12-20 (BGBl. I 2018 S. 2619)"),
     ("Art", "Verkündung im Bundesgesetzblatt (Datum = Ausgabetag; das Inkrafttreten regelt die Vorschrift selbst)")],  # 0fb52c8b
    [("In-force", "2018-12-21"),
     ("In-Kraft-Quelle", "Inkrafttretensregel des ändernden Gesetzes (Tag nach der Verkündung)")],  # 79866590
]


def test_de_publication_commit_is_not_commencement():
    assert _de_commencement(DE_COMMITS) == "2018-12-21"


def test_de_land_gazette_commit_is_not_commencement():
    amtsblatt = [("In-Kraft", "2025-09-12"), ("In-force", "2025-09-12"),
                 ("Art", "Verkündungs-/Amtsblatt, wie veröffentlicht (Datum = Ausgabetag; das Inkrafttreten regeln die Vorschriften selbst)")]  # e8ea11bc
    assert _de_commencement([amtsblatt]) is None


def test_de_not_determined_is_unknown():
    # FLAG-30138: the publisher filled the issue day; the law default would be +14
    c = [[("In-force", "2018-12-20"), ("In-Kraft-Quelle", "nicht ermittelt; Tag der Verkündung")]]
    assert _de_commencement(c) is None
    assert _ref("de", "default", 0, "2018-12-20") != "2018-12-20"


def test_de_reader_if_present():
    for name in ("compiler.frontends.de_git.versions",):  # ee_git.commencement takes one record (EE only)
        try:
            mod = importlib.import_module(name)
        except ModuleNotFoundError:
            continue
        fn = getattr(mod, "commencement", None)
        if fn is None:
            continue
        assert fn(DE_COMMITS) == "2018-12-21"
        return
    pytest.skip("no DE version reader with commencement() on main (FLAG-30137, FLAG-30138)")
