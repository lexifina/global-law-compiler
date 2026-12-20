"""An enactment's sections do not restart at the numbered rows of a table."""
import pytest
from .test_shared_boundaries import _nodes


GAZETTE = ('It is hereby enacted as follows:\n'
           '1. Short title and commencement.---( 1) This Act may be called the Amendment Act.\n'
           '2. General Amendment of the Khyber Pakhtunkhwa Act No. IV of 2006.---Text:\n'
           '3. First table entry\n4. Second table entry\n'
           '103 KHYBER PAKHTUNKHWA GOVERNMENT GAZETTE, EXTRAORDINARY, 27th MARCH, 2025.\n'
           '5. Third table entry\n'
           '3. Amcndmcnt of section 4 of the Khyber Pakhtunkhwa Act No IV of 2006.---Text.\n'
           'KHYBERPAKHTUNKHWASOVERNMENT GAZETT£, EKTRAORDINARY, 27th ARCH,2025. 104\n'
           '4. Insertion of section 7 of the Khyber Pakhtunkhwa Act No. IV of 2006.---Text.\n'
           'BY ORDER OF MR. SPEAKER\nPROVINCIAL ASSEMBLY OF KHYBER\nPAKHTUNKHWA\nSecretary.\n')


def test_repeated_issue_and_sequence_beat_table_numbers():
    rows, _ = _nodes(GAZETTE, unit='s:pk-kp', lang='en')
    body = [(n.get('label_raw'), len(n['segments']), t[:6]) for n, t in rows if n['kind'] == 'provision']
    assert body == [('1.', 1, '1. Sho'), ('2.', 2, '2. Gen'), ('3.', 1, '3. Amc'), ('4.', 1, '4. Ins')]
    assert [t[:7] for n, t in rows if n['kind'] == 'furniture'] == ['103 KHY', 'KHYBERP', 'BY ORDE']


@pytest.mark.parametrize('change', [(' 104', ' 105'), ('3. Amc', '7. Amc'), (' 104', ''), ('2025.', '2023.')])
def test_require_consistent_headers_and_section_captions(change):
    rows, _ = _nodes(GAZETTE.replace(*change, 1), unit='s:pk-kp', lang='en')
    assert not any('GAZET' in t and n['kind'] == 'furniture' for n, t in rows)
