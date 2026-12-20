"""W3C Namespaces in XML 1.0 §§2,6: identify vocabulary by binding, not spelling.

Isolated scanner fixtures, not claims about schema-valid publications.
"""
import unittest

import pytest

from compiler.frontends.clml import adapter as uk
from compiler.frontends.fmx import adapter as eu


LEG = 'http://www.legislation.gov.uk/namespaces/legislation'
META = 'http://www.legislation.gov.uk/namespaces/metadata'


class Names(unittest.TestCase):
    # FLAG-30115 reconciled 2026-12-16: fixed in clml 189a34c9 (glc-p1-uk-flags, in main 5143a65); regression guard
    def test_uk_scope(self):
        data = f'''<Legislation xmlns="{LEG}" xmlns:a="{LEG}">
        <a:P1>A</a:P1><a:P1 xmlns:a="urn:other">B</a:P1><a:P1>C</a:P1>
        <P1 xmlns="urn:other">D</P1></Legislation>'''.encode()
        blob, _, els, *_ = uk.parse(data)
        self.assertTrue(all(w in blob for w in (b'A', b'B', b'C', b'D')))
        self.assertEqual(uk.count_p1(els), 2)

    # FLAG-30115 reconciled 2026-12-16: fixed in clml 189a34c9 (glc-p1-uk-flags, in main 5143a65); regression guard
    def test_uk_dates(self):
        data = f'''<Legislation xmlns="{LEG}"><m:Metadata xmlns:m="{META}">
        <m:Made Date="2002-01-01"/><m:Made xmlns:m="urn:other" Date="2003-01-01"/>
        <m:ComingIntoForce><m:DateTime xmlns:m="urn:other" Date="2004-01-01"/>
        <m:DateTime Date="2005-01-01"/></m:ComingIntoForce>
        </m:Metadata></Legislation>'''.encode()
        ev, ve, _ = uk.meta.dates(uk.scan(data)[0], 'h', 'w', '2026-01-01')
        self.assertEqual(([r['date'] for r in ev], [r['valid_from'] for r in ve]),
                         (['2002-01-01'], ['2005-01-01']))

    # FLAG-30115 reconciled 2026-12-16: fixed in clml 189a34c9 (glc-p1-uk-flags, in main 5143a65); regression guard
    def test_uk_links(self):
        data = f'''<Legislation xmlns="{LEG}" xmlns:m="{META}">
        <m:Metadata><m:Commenced><m:Citation>M</m:Citation></m:Commenced></m:Metadata>
        <Citation>A</Citation><Citation xmlns="urn:other">B</Citation></Legislation>'''.encode()
        blob, _, els, ext, *_ = uk.parse(data)
        self.assertEqual([blob[slice(*ext[e.i])] for e in uk.citations(els, ext)], [b'M', b'A'])

    def test_eu_articles(self):
        data = b'''<ACT><ARTICLE>A</ARTICLE><ARTICLE xmlns="urn:other">B</ARTICLE>
        <ARTICLE>C</ARTICLE></ACT>'''
        blob, _, els, *_ = eu.parse(data)
        self.assertIn(b'B', blob)
        self.assertEqual(eu.count_articles(els), 2)

    def test_eu_links(self):
        data = b'''<ACT xmlns:z="urn:other"><LINK>A</LINK><z:LINK>B</z:LINK>
        <REF.DOC xmlns="urn:other">C</REF.DOC><REF.DOC.OJ>D</REF.DOC.OJ></ACT>'''
        blob, _, els, ext, *_ = eu.parse(data)
        self.assertEqual([blob[slice(*ext[e.i])] for e in eu.references(els, ext)], [b'A', b'D'])
