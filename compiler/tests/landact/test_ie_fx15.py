"""Irish captions printed before a '## N.' marker; an explanatory note before the first schedule (FX15, TRIAGE4 46337938)."""
from .test_ie_fx2 import FRONT, emit, texts

ENACT = 'The Minister, in exercise of the powers conferred on him, hereby makes the following Regulations:\n\n'


def test_the_first_caption_after_the_enabling_words_is_the_first_regulations():
    text = FRONT + ('Notice of the making of this Statutory Instrument was published in “Iris Oifigiúil” of '
                    '4th May, 1990.\n\n' + ENACT + 'Citation and commencement\n\n## 1.\n\n'
                    '1. These Regulations may be cited as the Test Regulations 1990.\n\n'
                    '“Principal Regulations” defined.\n\n## 2.\n\n'
                    '2. In these Regulations, “Principal Regulations” means the Test Regulations 1980.\n\n'
                    'Amendment of Regulation 4 of the Principal Regulations (Authorisation of electronic communications '
                    'networks and services).\n\n## 3.\n\n3. Regulation 4 of the Principal Regulations is amended.\n')
    rows = emit(text)
    pre = texts(rows, text, 'preamble')
    assert pre and pre[0].rstrip().endswith('following Regulations:')
    heads = [t.strip() for t in texts(rows, text, 'heading')]
    assert 'Citation and commencement' in heads and '“Principal Regulations” defined.' in heads
    assert any(t.startswith('Amendment of Regulation 4') for t in heads)
    assert not any(t.rstrip().endswith(('defined.', 'services).')) for t in texts(rows, text, 'provision'))


def test_body_lines_before_a_marker_stay_in_their_provision():
    text = FRONT + (ENACT + 'Citation\n\n## 1.\n\n1. These Regulations may be cited as the Test Regulations 1990.\n\n'
                    'Revocation\n\n## 2.\n\n2. The following is deleted from the list in the Schedule to the Act of 1980:\n\n'
                    'European Communities (Marketing Standards) (Crops and Oils) Regulations 2010 (S.I. No. 153 of 2010).\n\n'
                    '## 3.\n\n3. The note at the back of the licence is substituted by:\n\n'
                    '“Copyright: This licence does not authorise any infringement of copyright.”.\n\n'
                    '## 4.\n\n4. These Regulations come into operation on 1 June 1990.\n')
    rows = emit(text)
    heads = [t.strip() for t in texts(rows, text, 'heading')]
    assert 'Citation' in heads and 'Revocation' in heads
    assert not any(t.startswith(('European Communities', '“Copyright')) for t in heads)


def test_the_enabling_words_are_never_a_caption():
    text = FRONT + ('S.I. No. 1 of 1990.\n\nTEST (MISCELLANEOUS PIECE GOODS) ORDER, 1990.\n\n'
                    'The Government, in exercise of the powers conferred on them by the Control of Imports Acts, 1934 to '
                    '1964, hereby order as follows:—\n\n## 1.\n\n1. This Order may be cited as the Test Order, 1990.\n\n'
                    '## 2.\n\n2. This Order shall come into operation on 1 June 1990.\n')
    rows = emit(text)
    assert not any('in exercise of the powers' in t for t in texts(rows, text, 'heading'))


def test_an_explanatory_note_before_the_first_schedule_ends_the_last_rule():
    text = FRONT + (ENACT + 'Citation\n\n## 1.\n\n1. These Rules may be cited as the Test Rules 1990.\n\n'
                    'Revocation\n\n## 2.\n\n2. The Test Rules 1979 are hereby revoked.\n\n'
                    'EXPLANATORY NOTE\n\n(This note is not part of the Instrument and does not purport to be a legal '
                    'interpretation.)\n\nThese Rules provide for applications.\n\nSCHEDULE\n\nFORM 1\n\nName of applicant:\n')
    rows = emit(text)
    assert not any('EXPLANATORY NOTE' in t for t in texts(rows, text, 'provision'))
    ann = texts(rows, text, 'annex')
    assert len(ann) == 1 and 'FORM 1' in ann[0] and 'EXPLANATORY' not in ann[0]
