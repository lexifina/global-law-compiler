# proof-id: pf-f5fc7d89f605
"""Türkiye, two centre regulations, article 12: an advisory board of nine with at most eight members. No. 46301 (Kafkas) and no. 33723 (Pamukkale).
Text: 46301: "iki öğretim elemanı ... müdür yardımcısı olarak görevlendirilir"; the board is "Müdür, müdür yardımcıları ile ... görevlendirilen beş üye olmak
üzere toplam dokuz üyeden oluşur". 33723: "bir veya en çok iki kişi" as deputies, then the same five and nine.
Encoded: people by the roles they hold, one person possibly several; the director may also stand outside the board.
Assumed: one director; no other way onto the board.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from boards import done, too_small

too_small(9, {'director': (0, 1), 'deputies': (2, 2), 'appointed': (5, 5)}, '46301: ')
too_small(9, {'director': (0, 1), 'deputies': (1, 2), 'appointed': (5, 5)}, '33723: ')
done()
