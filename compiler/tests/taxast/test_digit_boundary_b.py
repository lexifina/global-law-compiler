"""A CDATA delimiter does not separate adjacent digits in XML character data."""
import xml.etree.ElementTree as ET
import pytest
from compiler.frontends.taxast import spans

@pytest.mark.parametrize("source", ["<p>10<![CDATA[00]]></p>", "<p><![CDATA[10]]>00</p>"])
@pytest.mark.parametrize("payload", ["10", "00", "10 00"])
def test_character_data_boundary(source, payload):
    plain = ET.fromstring(source).text
    assert plain == "1000"
    assert spans.check(payload, plain) not in spans.EXACT
    assert spans.check(payload, source) not in spans.EXACT


def test_real_space():
    assert spans.check("10 00", "<p>10 <![CDATA[00]]></p>") in spans.EXACT
