"""The production keys must bind the implementation used to partition and address a text."""
from pathlib import Path
from unittest.mock import patch

from compiler.frontends.un_pdf import adapter, b1


def test_source_digests_cover_shared_dependencies():
    actual = b1.build_spec()
    assert actual['adapter'] == adapter.IMPL
    assert actual == b1.build_spec()
    paths = {f'{p}/{m}.py' for p, names in [
        ('common', 'label_numbers marker_screen marker_sets enacted_spans furniture span_close heading_sets'),
        ('pdffam', 'adapter labels'), ('un_pdf', 'b1 adapter extract run shards')]
             for m in names.split()}
    opened = set()
    original = open

    def witness(path, *args, **kwargs):
        opened.add('/'.join(Path(path).resolve().parts[-2:]))
        return original(path, *args, **kwargs)

    with patch('builtins.open', witness):
        assert actual == b1.build_spec()
    assert not paths - opened
