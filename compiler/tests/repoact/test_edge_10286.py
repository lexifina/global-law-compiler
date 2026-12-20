from compiler.frontends.repoact.adapter import layout, _kind


def test_ministry_attachment_before_next_issue_section():
    cs = layout('3. § A.\n4. § B.\nX. Y. s. k.,\ngazdasági miniszter\n'
                'Melléklet az 52/2005. (VI. 29.) GKM rendelethez\nAdatok\nIII. rész HATÁROZATOK\nMás')[4]
    assert [(c['a'], _kind(c['path'])) for c in cs[-3:]] == [
        (2, 'furniture'), (4, 'annex'), (6, 'unparsed')]
