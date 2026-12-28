# proof-id: pf-a1e7607b04e8
"""Türkiye, two centre regulations whose advisory board is stated larger than its members: no. 24875 (Çanakkale), article 10, and no. 23554
(Istanbul Yeni Yüzyıl), article 10.
Text: 24875: the management board, "Merkez Müdürü ve müdür yardımcıları da dâhil ... toplam sekiz", and "görevlendirilen dört kişi olmak üzere toplam onbeş
kişiden oluşur" (eight and four, fifteen in all). 23554: under the director's chair, "görevlendirilen üç kişi olmak üzere toplam beş üyeden oluşur".
Encoded: people by the roles they hold, one person possibly several.
Assumed: 24875: the three deputies are already among the eight, as article 9 says; "dört kişi" is one group of four, not four from each source.
23554: the deputy has no seat of its own (article 8 lets the deputy act for the director).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from boards import control, done, people, too_small

too_small(15, {'management board': (8, 8), 'appointed': (4, 4)}, '24875: ')
too_small(5, {'director': (0, 1), 'appointed': (3, 3)}, '23554: ')
f, per, total = people(['management board', 'three deputies again', 'appointed'])
control('24875: fifteen needs the three deputies counted twice', 'sat', f, per['management board'] == 8, per['three deputies again'] == 3, per['appointed'] == 4, total == 15)
f, per, total = people(['director', 'deputy', 'appointed'])
control('23554: five needs a seat for the deputy', 'sat', f, per['director'] == 1, per['deputy'] == 1, per['appointed'] == 3, total == 5)
done()
