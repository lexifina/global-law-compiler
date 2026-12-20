"""Acts printed as numbered points that were held whole in one provision `text` (gazette class, FX3):
older Latvijas Vēstnesis cabinet layouts (lv_chunks2) and plain-text UA, AZ, UZ acts (point_series)."""
from compiler.tests.gazette.test_adapter import all_pass, bundle, rec
from compiler.frontends.gazette.adapter import as_text

LV = '''<div class="docContent">
<b>
</b><p align="RIGHT">Ministru kabineta noteikumi Nr.361</p>

<p align="RIGHT">Rīgā 2014.gada 1.jūlijā (prot. Nr.36 24.§)</p>
<b>
<h3 align="CENTER">Ciltsgrāmatas kārtošanas noteikumi</h3>
</b>
<p align="RIGHT"><i>Izdoti saskaņā ar likuma
<br>
7.panta otrās daļas 2.punktu</i></p>
<b>
<h4 align="center">I. Vispārīgie jautājumi</h4>
</b>
<p>1. Noteikumi nosaka kārtību.</p>
<p>2. Ciltsgrāmatu izmanto:</p>
<p>2.1. analīzei;</p>
<p>3. Izteikt 5.punktu šādā redakcijā:</p>
<p>"4. Šis nav šo noteikumu punkts."</p>
<p>4. Noteikumi stājas spēkā.</p>
<p align="RIGHT">Ministru prezidente <i>Laimdota Straujuma</i></p>

<p align="RIGHT">Zemkopības ministrs <i>Jānis Dūklavs</i></p>
<p align="RIGHT">1.pielikums<br>Ministru kabineta<br>noteikumiem Nr.361</p>
<p>Veidlapa.</p>

<div style="clear:both;"></div>    </div>'''

TV = '''<div class="docContent">
      <div class="TV206_87_92" title="galviņa(206)"><b>Ministru kabineta noteikumi Nr.15</b>
<br>
<br>Rīgā 2009.gada 6.janvārī (prot. Nr.1 12.§)</div>
<div class="TV207_87_92" title="nosaukums(207)">Aģentūras nolikums</div>
<div class="TV900_87_92" title="Izdoti saskaņā ar...(900)">Izdoti saskaņā ar Publisko aģentūru likuma 8.panta trešo daļu</div>
<div class="TV212" title="nodaļa/ daļa/ u.c.(212)">I. Vispārīgie jautājumi</div>
<div class="TV213" title="pants / punkts(213)">1. Aģentūra ir iestāde.</div>
<div class="TV213" title="pants / punkts(213)">2. Aģentūra izveidota:
<br>
<br>2.1. pakalpojumiem.</div>
<div class="TV216" title="amatpersonu paraksti(216)">Ministru prezidents I.Godmanis
<br>
<br>Iekšlietu ministrs M.Segliņš</div>
<div style="clear:both;"></div>    </div>'''

UA = '''КАБІНЕТ МІНІСТРІВ УКРАЇНИ
ПОСТАНОВА
від 31 грудня 2024 р. № 1556
Київ
Деякі питання передачі установи
Кабінет Міністрів України постановляє:
1. Передати державну бюджетну установу до сфери управління
Міністерства молоді та спорту.
2. Внести до актів Кабінету Міністрів України зміни, що додаються.
3. Міністерству молоді та спорту:
1) здійснити передачу установи;
Прем’єр-міністр України Д. ШМИГАЛЬ
ЗАТВЕРДЖЕНО
постановою Кабінету Міністрів України
від 31 грудня 2024 р. № 1556
ЗМІНИ,
що вносяться до актів Кабінету Міністрів України
1. У пункті 2 слова «освіти» замінити словами «спорту».
'''

AZ = '''Azərbaycan Respublikası Prezidentinin Fərmanı
Azərbaycan Respublikası Konstitusiyasının 109-cu maddəsinin 17-ci bəndini rəhbər tutaraq qərara alıram:
1. Proqram təsdiq edilsin.
2. Nazirlər Kabineti tədbirlər görsün.
İlham ƏLİYEV,
Azərbaycan Respublikasının Prezidenti
Bakı şəhəri, 6 yanvar 2026-cı il
'''

UZ = '''ЎЗБЕКИСТОН РЕСПУБЛИКАСИ ПРЕЗИДЕНТИНИНГ
ФАРМОНИ
Солиқ имтиёзлари тўғрисида
1. Вазирлик имтиёзларни қайта кўриб чиқсин.
2. Ўзбекистон Республикаси Президентининг айрим ҳужжатларига 1-иловага
мувофиқ ўзгартиришлар киритилсин.
Ўзбекистон Республикасининг
Президенти Ш. МИРЗИЁЕВ
Тошкент шаҳри,
2024 йил 18 сентябрь,
№ ПФ–140.
Ўзбекистон Республикаси Президентининг
2024 йил 18 сентябрдаги ПФ–140-сонли Фармонига
1-ИЛОВА
Ўзгартиришлар
'''


def nodes(text, unit):
    data = text.encode()
    b, _ = bundle([(rec('sample', unit=unit), data)])
    all_pass(b)
    data = as_text(data)
    return [(n['kind'], data[n['segments'][0][1]:n['segments'][0][2]].decode(), (n.get('ext') or {}).get('role'),
             (n.get('ext') or {}).get('path')) for n in b.rows('node') if n['kind'] != 'instrument']


def kinds(out, k):
    return [t for kk, t, *_ in out if kk == k]


def test_lv_older_layout_points_signers_annex():
    out = nodes(LV, '2:lv-vestnesis-cabinet-originals20')
    assert [t[:6] for t in kinds(out, 'provision')] == ['<p>1. ', '<p>2. ', '<p>3. ', '<p>4. ']
    assert '"4. Šis nav' in kinds(out, 'provision')[2]
    assert len(kinds(out, 'signature')) == 2
    assert kinds(out, 'annex')[0].startswith('<p align="RIGHT">1.pielikums')
    roles = [r for k, t, r, p in out if k == 'heading']
    assert roles == ['instrument_number', 'title', 'division_heading']
    assert any(k == 'preamble' and 'Izdoti saskaņā' in t for k, t, *_ in out)


def test_lv_tv_block_layout():
    out = nodes(TV, '2:lv-vestnesis-cabinet-originalslegacy2009')
    assert [t[-25:] for t in kinds(out, 'provision')] == ['punkts(213)">1. Aģentūra ir iestāde.</div>'[-25:],
                                                       '<br>2.1. pakalpojumiem.</div>'[-25:]]
    assert len(kinds(out, 'signature')) == 1
    assert any(k == 'note' and r == 'date' and t.startswith('Rīgā 2009') for k, t, r, p in out)


def test_ua_resolution_points_signer_attachment():
    out = nodes(UA, '2:ua-courier-single-adoption-gazette-r2')
    assert [t[:3] for t in kinds(out, 'provision')] == ['1. ', '2. ', '3. ']
    assert kinds(out, 'signature') == ['Прем’єр-міністр України Д. ШМИГАЛЬ']
    assert kinds(out, 'annex')[0].startswith('ЗАТВЕРДЖЕНО')
    assert kinds(out, 'preamble')[0].endswith('Кабінет Міністрів України постановляє:')


def test_az_decree_and_uz_decree():
    out = nodes(AZ, '2:az-azerbaycan-gazette-presidential-r2-recovered')
    assert len(kinds(out, 'provision')) == 2
    assert kinds(out, 'signature')[0].endswith('Bakı şəhəri, 6 yanvar 2026-cı il')
    out = nodes(UZ, '2:uz-parliament-gazette-laws-decrees-original')
    assert len(kinds(out, 'provision')) == 2 and kinds(out, 'provision')[1].endswith('киритилсин.')
    assert kinds(out, 'signature')[0].startswith('Ўзбекистон Республикасининг\nПрезиденти Ш. МИРЗИЁЕВ')
    assert kinds(out, 'annex')[0].startswith('Ўзбекистон Республикаси Президентининг\n2024 йил')


def test_other_units_stay_whole():
    out = nodes(UA, '2:test')
    assert len(kinds(out, 'provision')) == 1 and not kinds(out, 'signature')
