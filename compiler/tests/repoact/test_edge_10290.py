from compiler.frontends.repoact.adapter import layout


def test_wrap_between_ordinal_and_division_marker():
    cs = layout('YÖNETMELİK\nBİRİNCİ\nBÖLÜM\nAmaç,\nKapsam ve Tanımlar\nAmaç\n'
                'MADDE 1 – A.\nKapsam\nMADDE 2 – B.')[4]
    assert cs[0]['b'] == 1 and cs[1]['a'] == 5
    assert cs[1]['context'] == ['chap:1']


def test_wrapped_division_and_caption_repeat_opening_word():
    cs = layout('YÖNETMELİK\nMADDE 1 – A.\nİKİNCİ\nBÖLÜM\nTemsilciliğin\nKuruluş İlkeleri\n'
                'Temsilciliğin\nkuruluşu\nMADDE 2 – B.')[4]
    assert cs[-1]['a'] == 6
