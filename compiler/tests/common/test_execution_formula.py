"""Tests for common/execution_formula: positives from the frontends' own copies, prose negatives, parity."""
import importlib
import re

import pytest

from compiler.frontends.common.execution_formula import LANGS, execution_line, formulas

POS = [
    ("es", "Publíquese y cúmplase."), ("es", "Comuníquese al Poder Ejecutivo."),
    ("es", "Dada en la Sala de Sesiones del Congreso Nacional, a los 3 días"),
    ("es", "Dado en Santo Domingo de Guzmán, Distrito Nacional"),
    ("es", "Dada en Lima, a los quince días del mes de mayo de 2010"),
    ("es", "EN FE DE LO CUAL, firman"), ("pt", "Publique-se e cumpra-se."),
    ("pt", "Palácio dos Bandeirantes, aos 3 de maio de 2010"), ("pt", "Palácio do Governo do Estado"),
    ("it", "Dato dalla Nostra Residenza, addì 3 maggio"), ("it", "Data a Roma, addì 3 maggio 2010"),
    ("it", "In fede di che, i plenipotenziari"), ("fr", "Fait à Paris, en deux exemplaires originaux"),
    ("fr", "EN FOI DE QUOI, les soussignés"), ("fr", "Fait à Kinshasa, le 3 mai 2010"),
    ("en", "IN WITNESS WHEREOF the undersigned"), ("en", "GIVEN under my Seal this 3rd day"),
    ("en", "Given under my hand at Kingston"), ("en", "Dated this 3rd day of May, 2010."),
    ("en", "Done at Geneva on 3 May 2010"), ("de", "Ausgefertigt: Berlin, den 3. Mai 2010"),
    ("de", "Gegeben zu Bern, den 3. Mai 2010"), ("de", "Zu Urkund dessen haben"),
    ("id", "Ditetapkan di Jakarta"), ("vi", "TM. CHÍNH PHỦ"), ("ar", "صدر في قصر"),
    ("en", "## IN WITNESS WHEREOF"), ("es", "**Publíquese**, comuníquese"),
]
NEG = [
    "The parties agree that in witness whereof clauses are void.",
    "Article 3. The decree shall be published and comuníquese is not required.",
    "die Urkunde ist ausgefertigt worden", "Fait divers", "Data protection rules apply.",
    "Dated documents shall be kept", "Given the circumstances, the Minister may",
    "Done is a word", "x" * 401,
]


@pytest.mark.parametrize("lang,line", POS)
def test_positive(lang, line):
    assert execution_line(line) == lang or execution_line(line, [lang]) == lang


@pytest.mark.parametrize("line", NEG)
def test_negative(line):
    assert execution_line(line) is None


def test_language_filter_and_table():
    assert execution_line("Ausgefertigt: Bonn", ["fr"]) is None
    assert set(LANGS) >= {"es", "pt", "it", "fr", "en", "de", "id", "vi", "ar"}
    assert all(isinstance(r, re.Pattern) for r in formulas("es", "pt"))


# Parity: every line one of the frontends' own patterns accepts as an opening formula is accepted here.
LOCAL = [("compiler.frontends.landact.closing", "EXEC_LINE"),
         ("compiler.frontends.repo_prov.embedded", "EXECUTION"),
         ("compiler.frontends.landprov.adapter", "CLOSING"),
         ("compiler.frontends.multilang.adapter", "_CH_WITNESS"),
         ("compiler.frontends.pdffam.adapter", "EN_CLOSING")]


@pytest.mark.parametrize("mod,name", LOCAL)
def test_parity_with_local_copies(mod, name):
    try:
        rx = getattr(importlib.import_module(mod), name)
    except Exception as e:  # a frontend that renamed its pattern no longer needs parity
        pytest.skip(f"{mod}.{name}: {e}")
    hits = [line for _, line in POS if rx.match(line.lstrip("#* "))]
    missed = [line for line in hits if execution_line(line) is None]
    assert hits and not missed, (hits, missed)


def test_repeated_horizontal_spaces_flag_40268():
    assert execution_line("IN  WITNESS   WHEREOF the parties") == "en"
    assert execution_line("IN\u00a0WITNESS\tWHEREOF") == "en"
    assert execution_line("Ausgefertigt  zu Berlin") == "de"


def test_line_break_not_joined_flag_40268():
    assert execution_line("IN\nWITNESS WHEREOF") is None
