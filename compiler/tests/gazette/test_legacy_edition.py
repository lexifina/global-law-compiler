from compiler.tests.gazette.test_absorption import rows


FORM = '''<div class="docContent"><b>
</b><p align="RIGHT">Ministru kabineta noteikumi Nr.1</p>
<p align="RIGHT">Rīgā 2012.gada ...</p>
<b><h4 align="center">Grozījumi</h4></b>
<p align="RIGHT"><i>Izdoti saskaņā ar likumu</i></p>
<p>1. Izdarīt ...</p><p>1.1. izteikt ...</p>
<p>2. Noteikumi stājas spēkā.</p>
<p align="RIGHT">Amats <i>A</i></p>
<p align="RIGHT">Amats <i>B</i><i>C</i></p>
<div style="clear:both;"></div></div>'''


def test_right_aligned_legacy_edition():
    r = rows(FORM)
    assert [t for k,t in r if k == 'provision'] == ['<p>1. Izdarīt ...</p><p>1.1. izteikt ...</p>',
                                                   '<p>2. Noteikumi stājas spēkā.</p>']
    assert sum(k == 'signature' for k,t in r) == 2


def test_spare_italics_inside_body():
    assert not any(k == 'signature' for k,t in rows(FORM.replace('<i>C</i>','C')))
