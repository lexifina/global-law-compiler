# proof-id: pf-d5956b00eb4a
"""Belgium (Wallonia), decree of 8 November 2018, article 25 = CWASS article 43/22, 3°: a fine that cannot be set.
Text: "une amende de 500 à 125 euros par attestation de soins établie erronément".
Encoded: the fine for one certificate is any real number of euros, at least 500 and at most 125.
Assumed: "de ... à ..." gives a lower and an upper limit, both included, as elsewhere in the article.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from bands import reversed_range

reversed_range(500, 125, 'euros', 50)
