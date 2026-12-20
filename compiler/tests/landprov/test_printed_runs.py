"""Boundaries printed inside prefaces, municipal material, and incorporated documents."""
from _lp_util import build, kind, text
from compiler.frontends.landprov import adapter


def test_amending_decision_before_consolidation():
    raw = ('全国人民代表大会常务委员会关于修改\n\n《中华人民共和国中国人民银行法》的决定\n\n(2003年12月27日第十届全国人民代表大会常务委员会第六次会议通过)\n\n第十届全国人民代表大会常务'
           '委员会第六次会议决定对《中华人民共和国中国人民银行法》作如下修改：\n\n一、第一条修改为：“为了确立中国人民银行的地位，明确其职责，保证国家货币政策的正确制定和执行，建立和完善中央银行'
           '宏观调控体系，维护金融稳定，制定本法。”\n\n二、第二条第二款修改为：“中国人民银行在国务院领导下，制定和执行货币政策，防范和化解金融风险，维护金融稳定。”\n\n三、第四条第一款修改为：'
           '“中国人民银行履行下列职责：\n\n“(一)发布与履行其职责有关的命令和规章；\n\n“(二)依法制定和执行货币政策；\n\n本决定自2004年2月1日起施行。\n\n《中华人民共和国中国人民银行法'
           '》根据本决定作相应修改并对条款顺序作相应调整，重新公布。\n\n中华人民共和国中国人民银行法\n\n(1995年3月18日第八届全国人民代表大会第三次会议通过根\n\n据2003年12月27日第'
           '十届全国人民代表大会常务委员会第六次\n\n会议《关于修改<中华人民共和国中国人民银行法>的决定》修正)\n\n目\u3000\u3000录\n')
    out = build({'preamble.md': raw.encode()}, 0, unit='2:cn-gongbao-split')
    points = kind(out, 'paragraph', 'amendment_point')
    assert [p['label_raw'] for p in points] == ['一、', '二、', '三、']
    assert '本决定自' not in text(out, points[-1])
    assert not kind(out, 'provision')


def test_number_date_subject_basis_and_enactment():
    raw = ('Ministru kabineta noteikumi Nr. 103\nRīgā 1998.gada 24.martā (prot. nr.15 22.§)\nGrozījumi Mi'
           'nistru kabineta 1997.gada 21.janvāra noteikumos nr.49 "Noteikumi par Latvijas nepilsoņu pas'
           'ēm"\nIzdoti saskaņā ar likuma "Par to bijušās PSRS pilsoņu statusu,\nkuriem nav Latvijas vai '
           'citas valsts pilsonības" 3. un 4.pantu\nIzdarīt Ministru kabineta 1997.gada 21.janvāra notei'
           'kumos nr.49 "Noteikumi par Latvijas nepilsoņu pasēm" (Latvijas Vēstnesis, 1997, 27., 291./2'
           '92.nr.; 1998, 1./2.nr.) šādus grozījumus:\n')
    out = build({'preamble.md': raw.encode()}, 0, unit='2:lv-vestnesis-split')
    assert [text(out, h) for h in kind(out, 'heading')] == raw.splitlines()[:3:2]
    assert text(out, kind(out, 'enacting_words')[0]) == raw.splitlines()[-1]


def test_order_reprinted_before_decimal_point():
    raw = ('# § 202.1 Purpose.\nThe rules of this part prescribe procedures relating to Secretarial revi'
           'ew of any decision, report, order or action of the Maritime Subsidy Board (Board) pursuant '
           'to Department Order 117-A (31 FR 8087, 15331). Section 6 of Department Order 117-A is repri'
           'nted here for the convenience of the public.\nSec. 6. Review and finality of actions by Mari'
           'time Subsidy Board..01 The Secretary of Transportation (')
    out = build({'sec-0001.md': raw.encode()}, 1, unit='2:us-cfr')
    heads = [text(out, h) for h in kind(out, 'heading')]
    assert 'Sec. 6. Review and finality of actions by Maritime Subsidy Board.' in heads
    assert len(kind(out, 'provision')) == 1


def test_certification_formula():
    raw = ('MUNICIPALIDAD DE PARAÍSO\nCONCEJO MUNICIPAL\nCERT-07-2021\nCERTIFICA:\nQue el Concejo Municipal'
           ' de Paraíso en la sesión extraordinaria 17 celebrada el día 09 de julio 2020 en el artículo'
           ' II Dictámenes de Comisiones, inciso 3: Acuerdo 7 aprobó el Reglamento de Proveeduría de la'
           ' Municipalidad de Paraíso el cual literalmente dice:\nMUNICIPALIDAD DE PARAÍSO REGLAMENTO\nDE'
           ' PROVEEDURÍA MUNICIPAL\nCAPÍTULO I\nDisposiciones generales\nArtículo 1º-Objeto. El presente r'
           'eglamento se dicta con el fin de regular los procedimientos que regirán en las diferentes e'
           'tapas de la actividad contractual que despliegue la Municipalidad de Paraíso a través del D'
           'epartamento de Proveeduría, de conformidad con el Código Municipal y sus reformas, la Ley d'
           'e Contratación Administrativa, el Reglamento a la Ley de Contratación Administrativa y sus '
           'reformas y el Reglamento sobre el Refrendo de las Contrataciones de la Administración Públi'
           'ca.\n')
    out = build({'articulo-1.md': raw.encode()}, 1, unit='l:cr')
    assert text(out, kind(out, 'enacting_words')[0]) == 'CERTIFICA:'
    assert 'CERT-' not in text(out, kind(out, 'heading')[0])


def test_alphabetic_municipal_section():
    raw = ('MUNICIPALIDAD DE RÍO CUARTO\nCONCEJO MUNICIPAL DE RÍO CUARTO\nEl Concejo Municipal de Río Cua'
           'rto en la Sesión Ordinaria celebrada el 27 de marzo del 2023, de manera presencial, mediant'
           'e Artículo N° V, Acuerdo N° 10, Acta N° 201-2023, Acordó: Aprobar el proyecto "Reglamento d'
           'e Atención de Denuncias de la Auditoría Interna de la Municipalidad de Río Cuarto" y su res'
           'pectiva publicación. Adicionalmente autorizar a la administración a hacer la respectiva pub'
           'licación del "Reglamento de Atención de Denuncias de la Auditoría Interna de la Municipalid'
           'ad de Río Cuarto" en el Diario Oficial La Gaceta. El proyecto de reglamento fue sometido a '
           'consulta pública no vinculante por el periodo de 10 días hábiles en cumplimiento del artícu'
           'lo 43 del Código Municipal, a raíz de la cual no se recibieron observaciones. Consecuenteme'
           'nte, el Concejo Municipal de Río Cuarto en ejercicio de la potestad de creación de normativ'
           'a reglamentaria dada por el artículo 13 inciso c) del Código Municipal, dicta:\nREGLAMENTO D'
           'E ATENCIÓN DE DENUNCIAS\nDE LA AUDITORÍA INTERNA DE LA\nMUNICIPALIDAD DE RÍO CUARTO\nSECCIÓN A'
           '\nAspectos Generales\nArtículo 1º-Procedimiento para atención de denuncias. La Auditoría Inte'
           'rna de la Municipalidad mediante documento formal elaborará un procedimiento interno para l'
           'a atención de denuncias planteadas ante esta Auditoria.\n')
    out = build({'articulo-1.md': raw.encode()}, 1, unit='l:cr')
    assert 'SECCIÓN A\nAspectos Generales' in [text(out, n) for n in kind(out, 'heading')]


def test_place_province_date():
    raw = ('Artículo 22.-Creación de procedimiento. Será responsabilidad del Titular de la Auditoría In'
           'terna, confeccionar el procedimiento de atención de denuncia y su actualización cuando corr'
           'esponda.\nRige a partir de su publicación en el Diario Oficial La Gaceta.\nRío Cuarto, Alajue'
           'la, 29 de marzo del 2023.\n')
    out = build({'articulo-22.md': raw.encode()}, 1, unit='l:cr')
    assert raw.splitlines()[-1] not in text(out, kind(out, 'provision')[0])
    assert any(raw.splitlines()[-1] in text(out, n) for n in out['node'] if n['kind'] not in ('provision', 'act'))


def test_unnumbered_municipal_publication():
    raw = ('MUNICIPALIDAD DE SAN JOSÉ\nCLASIFICACIÓN DE ACTIVIDADES ECONÓMICAS, ZONIFICACIÓN Y\nCONDICION'
           'ANTES PARA EL CANTÓN SAN JOSÉ (CIIU4)\nDOCUMENTO CONEXO\nREGLAMENTOS DE DESARROLLO URBANO DEL'
           ' CANTÓN SAN JOSÉ\nSÉTIMA MODIFICACIÓN\nDirección Desarrollo Urbano\nGerencia Gestión Municipal'
           ' y Desarrollo Urbano\nMunicipalidad de San José\n2023\nPRESENTACIÓN\nEl Departamento de Asuntos'
           ' Económicos y Sociales de la Secretaría de las Naciones Unidas, a través de su División de '
           'Estadística, elaboró la versión original de la Clasificación Industrial Internacional Unifo'
           'rme (CIIU) en 1948, con el propósito principal de ofrecer un conjunto de categorías de acti'
           'vidades que se puedan utilizar para la reunión y difusión de datos estadísticos de acuerdo '
           'con esas actividades, y como instrumento importante para comparar a nivel internacional y n'
           'acional los datos estadísticos sobre las actividades económicas. Desde entonces se han hech'
           'o varias revisiones hasta la versión actual CIIU4 aprobada en marzo del 2006.\n')
    out = build({'articulo-1.md': raw.encode()}, 1, unit='l:cr')
    assert 'PRESENTACIÓN' in [text(out, n) for n in kind(out, 'heading')]
    assert not text(out, kind(out, 'heading')[0]).startswith('El Departamento')


def test_office_at_end():
    lines = ['MUNICIPALIDAD DE CARTAGO', 'El Concejo Municipal de la Municipalidad del Cantón Central de Cartago,',
             'Alcalde Municipal.—']
    assert adapter._execution(lines, 0, len(lines), 'l:cr') == (2, [])
