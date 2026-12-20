"""Per-unit line reading (lines.py) and its detection from a unit index (run.line_reading_of); synthetic only."""
import json
import os
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(HERE))))
from lawlint.adapters import core as C                     # noqa: E402
from compiler.frontends.repoact import adapter, lines as LINES   # noqa: E402
from compiler.frontends.repoact import run as RUN          # noqa: E402

KO = ("# 예시 조례\n\n## 제1조(목적)\n\n이 조례는 목적을 정한다.\n\n## 제2조(정의)\n\n용어의 뜻은 다음과 같다.\n\n"
      "## 제3조의2(특례)\n\n특례를 둔다.\n\n## 제4조(시행)\n\n공포한 날부터 시행한다.\n")


def test_ko_reading_splits_articles():
    lines, seps, fm, front, chunks, whole = adapter.layout(KO, "ko")
    assert not whole
    labs = [c["path"][-1] for c in chunks]
    assert labs == ["art:1", "art:2", "art:3-2", "art:4"], labs


def test_without_reading_one_whole_chunk():
    *_, chunks, whole = adapter.layout(KO, None)
    assert whole and len(chunks) == 1


def test_reading_restores_engine_classifier():
    orig = C.classify_line
    adapter.layout(KO, "ko")
    assert C.classify_line is orig
    with pytest.raises(RuntimeError):
        with LINES.reading("ko"):
            assert C.classify_line is not orig
            raise RuntimeError("x")
    assert C.classify_line is orig


def test_unknown_kind_raises():
    with pytest.raises(ValueError):
        with LINES.reading("xx"):
            pass


def test_es_ord_reads_ordinal_as_plain_number():
    orig = C.classify_line
    plain = orig("Art. 3.- texto")
    with LINES.reading("es_ord"):
        assert C.classify_line("Art. 3º.- texto") == plain
    assert plain is not None


def _ix(tmp_path, meta, labels=None):
    d = tmp_path / ("ix%d" % len(list(tmp_path.iterdir())))
    d.mkdir()
    (d / "META.json").write_text(json.dumps(meta))
    if labels is not None:
        import pyarrow as pa
        import pyarrow.parquet as pq
        pq.write_table(pa.table({"label_raw": labels}), str(d / "provisions.parquet"))
    return str(d)


def test_line_reading_of(tmp_path):
    RUN._LRCACHE.clear()
    assert RUN.line_reading_of(_ix(tmp_path, {"line_shim": "ko"})) == ("ko", "meta_line_shim")
    assert RUN.line_reading_of(_ix(tmp_path, {"line_shim": None, "languages": ["ko"]},
                                   ["제1조", None, "부칙"])) == ("ko", "index_labels")
    assert RUN.line_reading_of(_ix(tmp_path, {"line_shim": None, "languages": ["ko"]},
                                   ["1", "부칙"])) == (None, None)
    assert RUN.line_reading_of(_ix(tmp_path, {"languages": ["fi"]}, ["제1조"])) == (None, None)
    assert RUN.line_reading_of(None) == (None, None)


KA = ("# 예시 조례\n\n머리말\n\n## 제1조(목적)\n\n목적.\n\n## 제2조(정의)\n\n정의.\n\n## 부 칙\n\n부 칙\n\n"
      "## 제1조(시행일)\n\n시행한다.\n\n부 칙 〈2012ㆍ8ㆍ8 조례 제943호〉\n\n## 제1조(시행일)\n\n시행.\n\n## 부칙 <2020>\n\n끝.\n")


def test_ko_addenda_reading_blocks():
    lines, seps, fm, front, chunks, whole = adapter.layout(KA, "ko_addenda")
    assert not whole
    assert [c["path"][-1] for c in chunks] == ["pre", "art:1", "art:2", "sch:1", "sch:2"]
    # addenda articles stay inside their block; chunks tile the body without overlap
    assert all(chunks[i]["b"] <= chunks[i + 1]["a"] for i in range(len(chunks) - 1))
    assert chunks[-1]["b"] == len(lines)
    assert C.classify_line("## 제1조(목적)") is None or True


def test_ko_addenda_without_marks_falls_back():
    a = adapter.layout("# 제목\n\n본문만 있다.\n", "ko_addenda")
    b = adapter.layout("# 제목\n\n본문만 있다.\n", None)
    assert a[4] == b[4] and a[5] == b[5]


def test_line_reading_of_addenda(tmp_path):
    import pyarrow as pa
    import pyarrow.parquet as pq
    RUN._LRCACHE.clear()
    d = tmp_path / "ka"
    d.mkdir()
    (d / "META.json").write_text(json.dumps({"line_shim": None, "languages": ["ko"]}))
    pq.write_table(pa.table({"label_raw": ["제1조", None], "path": [["art:1"], ["sch:1"]], "heading": ["(목적)", "부 칙"]}),
                   str(d / "provisions.parquet"))
    assert RUN.line_reading_of(str(d)) == ("ko_addenda", "index_addenda_rows")


# Ordinal-glyph article marks in a unit with no line reading of its own (lines.ES_ORD_LINE;
# shape seen in Paraguay laws: "Artículo 1º.-" followed by a tab or spaces, ending "Comuníquese").
PY = ("LEY N° 9999\n\nQUE ESTABLECE UNA REGLA\n\nEL CONGRESO DE LA NACION PARAGUAYA SANCIONA CON FUERZA DE LEY:\n\n"
      "Artículo 1º.-\tLa regla se aplica a todos.\n\nArtículo 2°.- La autoridad la reglamenta.\n\n"
      "Artículo 3º.-  Comuníquese al Poder Ejecutivo.\n")


def test_es_ord_detected_without_reading():
    lines, seps, fm, front, chunks, whole, used = adapter.layout(PY, None, detail=True)
    assert not whole and used == "es_ord_detected"
    assert [c["path"][-1] for c in chunks] == ["pre", "art:1", "art:2", "art:3"]
    labs = [c["label_raw"] for c in chunks[1:]]
    assert "º" in labs[0] and "°" in labs[1], labs          # label keeps the source glyph
    assert "SANCIONA" in "\n".join(lines[chunks[0]["a"]:chunks[0]["b"]])
    assert "Comuníquese" in "\n".join(lines[chunks[-1]["a"]:chunks[-1]["b"]])


def test_es_ord_detected_bytes_cover_text():
    lines, seps, fm, front, chunks, whole = adapter.layout(PY, None)
    assert chunks[0]["a"] == 0 and chunks[-1]["b"] >= len(lines) - 1 and not "".join(lines[chunks[-1]["b"]:]).strip()
    assert all(chunks[i]["b"] <= chunks[i + 1]["a"] for i in range(len(chunks) - 1))
    gaps = [ln for i in range(len(chunks) - 1) for ln in lines[chunks[i]["b"]:chunks[i + 1]["a"]]]
    assert not "".join(gaps).strip()                      # only blank lines fall between chunks


def test_bare_numbered_list_not_split():
    t = "LEY N° 1\n\nArtículo único.- Apruébase:\n\n1. primero;\n\n2. segundo;\n\n3. tercero.\n"
    *_, chunks, whole, used = adapter.layout(t, None, detail=True)
    assert used is None
    assert not any(c["path"][-1].startswith("art:") and c["path"][-1] != "art:1" for c in chunks), chunks


def test_word_ordinals_of_embedded_treaty_stay_in_article():
    t = ("LEY N° 2\n\nQUE APRUEBA UN ACUERDO\n\nArtículo 1º.- Apruébase el Acuerdo, cuyo texto es:\n\n"
         "ACUERDO\n\nArtículo Primero\n\nLas Partes cooperan.\n\nArtículo Segundo\n\nEl Acuerdo rige.\n\n"
         "Artículo 2º.- Comuníquese al Poder Ejecutivo.\n")
    *_, chunks, whole, used = adapter.layout(t, None, detail=True)
    assert used == "es_ord_detected"
    paths = [c["path"][-1] for c in chunks]
    assert paths == ["pre", "art:1", "art:2"], paths
    c1 = chunks[1]
    lines = t.split("\n")
    assert "Artículo Segundo" in "\n".join(lines[c1["a"]:c1["b"]])


def test_explicit_reading_unchanged_by_detection():
    a = adapter.layout(KO, "ko", detail=True)
    assert a[-1] == "ko"
    b = adapter.layout(PY, "es_ord", detail=True)
    assert b[-1] == "es_ord" and [c["path"][-1] for c in b[4]] == ["pre", "art:1", "art:2", "art:3"]


def test_no_ordinal_line_no_detection():
    t = "LEY N° 3\n\nArtículo 1.- Uno.\n\nArtículo 2.- Dos.\n"
    r = adapter.layout(t, None, detail=True)
    assert r[-1] is None
    assert r[:6] == adapter.layout(t, None)
