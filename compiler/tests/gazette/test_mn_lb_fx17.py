"""Gazette MN and LB (FX17, 18 Dec 2026): Mongolian government resolutions are read as points, signers and
attachments (class mn-whole-act-in-one-provision); facsimile-only stubs (LB, MN) hold no provision
(class lb-facsimile-stub-the-editorial-comment)."""
from compiler.frontends.gazette.adapter import layout

FM = '---\ndate: "2022-08-03"\nkind: "regulation"\nlanguage: "mn"\ntitle: "Журам шинэчлэн батлах тухай"\n---\n\n'
MN = FM + """МОНГОЛ УЛСЫН ЗАСГИЙН ГАЗРЫН ТОГТООЛ
2022 оны 8 дугаар                                          Улаанбаатар
сарын 3-ны өдөр                Дугаар 296                      хот

                    Журам шинэчлэн батлах тухай

       Ашигт малтмалын тухай хуулийн 3.2-т заасныг үндэслэн Монгол
Улсын Засгийн газраас ТОГТООХ нь:

       1.“Бичил уурхайгаар ашигт малтмал олборлох журам”-ыг хавсралт
ёсоор шинэчлэн баталсугай.

         2.Бичил уурхайгаар ашигт малтмал олборлох үйл ажиллагааг
зохион байгуулж ажиллахыг сайд нарт үүрэг болгосугай.

        МОНГОЛ УЛСЫН
        ЕРӨНХИЙ САЙД\t\t\t\tЛ.ОЮУН-ЭРДЭНЭ

        УУЛ УУРХАЙ, ХҮНД
        ҮЙЛДВЭРИЙН САЙД\t\t                        Г.ЁНДОН

                                 3612
 \u00d2\u00aa\u00d0\u00c8\u00c9\u00cd \u00cc\u00dd\u00c4\u00dd\u00dd\u00cb\u00dd\u00cb
 2022 \u00ee\u00ed \u00b950/1248/



                                     Засгийн газрын 2022 оны 8 дугаар
                                     сарын 3-ны өдрийн 296 дугаар
                                                     тогтоолын 1 дүгээр хавсралт

      БИЧИЛ УУРХАЙГААР АШИГТ МАЛТМАЛ ОЛБОРЛОХ ЖУРАМ

                            Нэг.Ерөнхий зүйл

       1.1.Бичил уурхайгаар ашигт малтмал олборлохтой холбогдсон
харилцааг энэ журмаар зохицуулна.

                                     Засгийн газрын 2022 оны 296 дугаар
                                                     тогтоолын 2 дугаар хавсралт

      ӨРГӨДЛИЙН МАЯГТ
"""


def _paths(text, cc):
    lines, fm, front, chunks, whole = layout(text, False, cc)
    return [(c['path'][0], c.get('note_role')) for c in chunks], whole, lines, chunks


def test_mn_resolution_points_signers_and_attachments():
    paths, whole, lines, chunks = _paths(MN, 'mn')
    assert not whole
    assert [p for p, _ in paths] == ['pre', 'par:1', 'par:2', 'sign', 'annex:1', 'annex:2']
    sign = next(c for c in chunks if c['path'] == ['sign'])
    held = '\n'.join(lines[sign['a']:sign['b']])
    assert 'МОНГОЛ УЛСЫН' in held and 'Г.ЁНДОН' in held
    ann = next(c for c in chunks if c['path'] == ['annex:1'])
    # the folio, running head and issue line printed before the attachment open it (no residue between)
    assert lines[ann['a']].strip() == '3612' and ann['a'] >= sign['b']


def test_mn_one_instruction_and_furniture_only_tail():
    text = FM + """МОНГОЛ УЛСЫН ЗАСГИЙН ГАЗРЫН ТОГТООЛ

                    Дүрэм батлах тухай

       Хөдөлмөрийн тухай хуулийн 147.3-т заасныг үндэслэн Монгол
Улсын Засгийн газраас ТОГТООХ нь:

        “Хөдөлмөрийн арбитрын дүрэм”-ийг хавсралт ёсоор баталсугай.

        МОНГОЛ УЛСЫН
        ЕРӨНХИЙ САЙД\t\t\tЛ.ОЮУН-ЭРДЭНЭ

                                1308
"""
    paths, whole, _l, _c = _paths(text, 'mn')
    assert [p for p, _ in paths] == ['pre', 'text', 'sign', 'cont']


def test_facsimile_stubs_hold_no_provision():
    lb = ('---\ntitle: "قانون رقم 27"\njurisdiction: "Lebanon"\ntext_availability: "facsimile_only"\n---\n\n'
          '<!-- Official Gazette facsimile only; use original_pdf. No authoritative machine-readable transcription. -->\n')
    mn = (FM + '[Official Cyrillic Gazette PDF retained in originals. The instrument and its numbered annexes were '
          'identified within the stated inclusive PDF pages. Use the facsimile, not this notice, as the enacted text.]\n')
    for text, cc in ((lb, ''), (mn, 'mn')):
        lines, fm, front, chunks, whole = layout(text, False, cc)
        assert chunks == [] and front[-1][3] == {'role': 'facsimile_locator'}


def test_mn_text_without_signer_stays_whole():
    paths, whole, _l, _c = _paths(FM + "1.Нэг зүйл.\n\n2.Хоёр зүйл.\n", 'mn')
    assert whole
