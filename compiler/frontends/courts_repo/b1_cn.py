"""B1 for the two SPC case series in china-law, using the steps of b1.py.

Gazette ids omit the series directory. Guiding ids omit the series directory but retain
最高人民法院/; cases attributed to another issuer are out of scope.
"""
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..'))
sys.path[:0] = [ROOT, os.path.join(ROOT, 'compiler/tests'), os.path.join(ROOT, 'compiler/frontends')]
from courts_repo import b1 as B, run as RR

STAGE_PUBLISHED = '/data/lint/ast-store/glc-f-courts-repo/b1-cn/stage'
FOLDER = {v: k for k, v in RR.CN_COURTS.items()}


def folder_of(court):
    return RR.CN_PREFIX + RR.CN_COURTS[court]


def configure(repo=os.path.expanduser('~/inputs-fcr/china-law.git')):
    B.PREFIX = RR.CN_PREFIX
    B.REPO = repo
    B.COMMIT = RR.CN_COMMIT
    B.GITHUB = 'lexifina/china-law (same commit)'
    B.ELIGIBLE_WHAT = 'for the two series of run.CN_COURTS (指导性案例 only under 最高人民法院/)'
    B.ID_FORM = 'cn-repo-spc-<series>/<rest without .md>'
    B.SCRIPT = 'b1_cn.py'
    B.SCOPE = {'典型案例': 'procuratorate compilations, not court decisions',
               '司法解释': 'judicial interpretations, not decisions',
               'other folders of china-law': 'outside the two SPC case series'}
    B.folder_of, B.court_of = folder_of, FOLDER.get
    B.KEY_PREFIX = {'cn-repo-spc-guiding': '最高人民法院/'}
    B.HELD = B.CB.CORPORA = STAGE_PUBLISHED
    B.CB.COUNT_BASIS = ('not_declared: no provision total in the case metadata or stated for the decision '
                        'in the body; numbered case, docket, batch and Gazette fields are not totals')
    B.COUNT_BY_SHA = {
        '29fdf0924c56dbdd089d6b6a6e0572d505cbdc5fc3a6445ff4fd9c21245e5c2c':
            '复印件共5页 and 复印件共3页 count photocopied pages in evidence',
        '6dfde0411aa44f79ba3ebeef5b42840eb6b649d6e3a6fba6bbd146f52211608d':
            '复印件共271页 and 译文共15页 count pages of a copy and translation',
        'ab969504fe07b3ef655481edc02648aed66cd2bd099e5a67fc51d52a63a00e75':
            '共25项权利要求 is a count of patent claims',
        '0446bbbae68a6b89d28fe94a262d4d8785bdd840b3e31ed112c9d47b411f9ea5':
            '共九条 counts the articles of 股权回购协议, not parts of the decision'}


if __name__ == '__main__':
    configure()
    B.main()
