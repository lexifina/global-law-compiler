from compiler.tests.landact.test_adapter import bundle, rec


def test_plain_chapter_before_section():
    text = ('# Regeling\n\nHoofdstuk I is van toepassing.\n\nHoofdstuk I Inleidende bepalingen\n\n'
            '## Section 1\n\nArtikel 1\n\nTekst.\n\n## Section 2\n\nArtikel 2\n\nSlot.\n').encode()
    b, _ = bundle([(rec('regeling'), text)])
    def owners(marker):
        pos = text.index(marker)
        return [n['kind'] for n in b.rows('node') if n['kind'] not in ('instrument', 'division')
                and any(a <= pos < z for _, a, z, _ in n['segments'])]
    assert owners(b'Hoofdstuk I is') == ['preamble']
    assert owners(b'Hoofdstuk I In') == ['heading']
