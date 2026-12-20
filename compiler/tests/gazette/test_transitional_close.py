"""A transitional series that opens inside the last article of a chapter closes that chapter: the
articles after 'TRANSITORIOS' sit in the transitional division, never in the chapter (Coach 1003b,
mx-sidof 2011/5175823: chapter [39315,44974) overlapped the transitional division [41974,43337))."""
from compiler.tests.gazette.test_adapter import bundle, rec, all_pass

DOC = ("---\ntitle: \"Decreto por el que se expide la Ley de Prueba\"\nlanguage: \"es\"\n---\n"
       "CAPÍTULO I\nDE LAS DISPOSICIONES GENERALES\n"
       "Artículo 1. La presente Ley es de orden público y de observancia general en toda la República.\n"
       "Artículo 2. Para los efectos de esta Ley se entenderá por Secretaría la Secretaría de Gobernación.\n"
       "CAPÍTULO II\nDE LA AUTORIDAD\n"
       "Artículo 3. La Secretaría aplicará esta Ley en el ámbito de su competencia y conforme a su reglamento.\n"
       "Artículo 4. La Secretaría podrá celebrar convenios con las entidades federativas para su aplicación.\n"
       "TRANSITORIOS\n"
       "PRIMERO. La presente Ley entrará en vigor el día siguiente al de su publicación en el Diario Oficial.\n"
       "SEGUNDO. Los procedimientos iniciados antes de su entrada en vigor se concluirán conforme a la ley anterior.\n"
       "Artículo Segundo.- Se reforma el artículo 35 de la Ley General de Población, para quedar como sigue:\n"
       "Artículo 35.- (Se deroga).\n"
       "Artículo 42.-...\nI. a V....\n"
       "Transitorio\n"
       "Único. El presente Decreto entrará en vigor el día siguiente al de su publicación en el Diario Oficial.\n"
       "México, D.F., a 9 de diciembre de 2010.- Dip. Jorge Carlos Ramirez Marin, Presidente.- Rúbrica.\n")


def _tree():
    b, st = bundle([(rec("trans-close", unit="2:mexico-federal-sidof-test"), DOC.encode("utf-8"))])
    return b, b.tables["node"]


def test_transitional_closes_the_chapter():
    b, nodes = _tree()
    all_pass(b)
    by = {n["node_key"]: n for n in nodes}
    tr = [n for n in nodes if n["kind"] == "division" and n["ext"].get("role") == "transitional"]
    assert len(tr) == 1
    chaps = [n for n in nodes if n["kind"] == "division" and n is not tr[0]]
    t0, t1 = tr[0]["segments"][0][1], tr[0]["segments"][0][2]
    for c in chaps:                                   # no chapter overlaps the transitional division
        s0, s1 = c["segments"][0][1], c["segments"][0][2]
        assert s1 <= t0 or s0 >= t1, (c["ext"].get("step"), s0, s1, t0, t1)
    for n in nodes:
        if n["kind"] == "provision" and n["ext"]["path"][0] == "trans":
            assert by[n["parent_key"]] is tr[0], n["ext"]["path"]
    arts = [n["ext"]["path"] for n in nodes if n["kind"] == "provision"]
    assert arts[:4] == [["chap:i", "art:1"], ["chap:i", "art:2"], ["chap:ii", "art:3"], ["chap:ii", "art:4"]] or \
        [a[-1] for a in arts[:4]] == ["art:1", "art:2", "art:3", "art:4"], arts


def test_quoted_amendment_keeps_heading_between_quotes():
    text = ('Artículo Primero.- Se reforma la Ley, para quedar como sigue:\n'
            'Artículo 1.- El presente artículo es de observancia general.\n\n'
            'Sección I\n\nDe la Guardia Nacional\n\n'
            'Artículo 2.- La Secretaría es competente.\n\n'
            'Artículo Segundo.- Se deroga el reglamento.\n')
    b, _ = bundle([(rec('quoted', unit='2:mx-dof-test'), text.encode())])
    all_pass(b)
    assert [n['kind'] for n in b.tables['node'] if n['kind'] != 'instrument'] == [
        'provision', 'quote', 'heading', 'quote', 'provision']


def test_next_enactment_leaves_transitional_division():
    text = DOC.split('Artículo Segundo.-')[0] + (
        'Artículo Segundo.- Se expide la Ley de Prueba, para quedar como sigue:\n'
        'CAPÍTULO I\nDISPOSICIONES GENERALES\n'
        'Artículo 1. Esta ley se aplicará a toda persona.\n'
        'Artículo 2. Esta Ley es de orden público.\n'
        'CAPÍTULO II\nDE LA AUTORIDAD\n'
        'Artículo 3. La Secretaría aplicará esta Ley en el ámbito de su competencia.\n')
    b, _ = bundle([(rec('enact', unit='2:mx-dof-test'), text.encode())])
    all_pass(b)
    paths = [n['ext']['path'] for n in b.tables['node'] if n['kind'] == 'provision']
    assert len(paths) >= 10 and all('trans' not in path for path in paths[-4:])


def test_signed_series_also_closes_chapter():
    text = DOC.split('Artículo Segundo.-')[0] + (
        'México, D.F., a 9 de diciembre de 2010.- Rúbrica.\n'
        'Artículo 14.- La autoridad aplicará las disposiciones de esta Ley.\n'
        'Artículo 15.- La autoridad reglamentará esta Ley.\n')
    b, _ = bundle([(rec('signed', unit='2:mx-dof-test'), text.encode())])
    all_pass(b)
    nodes = b.tables['node']
    assert any(n['kind'] == 'signature' for n in nodes)
    assert nodes[-1]['kind'] == 'provision' and nodes[-1]['parent_key'] == nodes[0]['node_key']
