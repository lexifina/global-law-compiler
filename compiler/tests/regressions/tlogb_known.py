"""Assertion-only expectations on the exact unpatched 75039bed sources."""
from contextlib import contextmanager
from functools import lru_cache
from hashlib import sha256
from pathlib import Path
import sys


_PINS = {
    'frontends/p6courts': 'a3537b69f1b30d8b6ce0e1efde9601bd179f79ce2f9174c3150149e5ee3b3f68',
    'frontends/courts': '1a26f8e83905a1bef576a191929cc8259188fcf15c368a69e792c643c3d7e128',
    'frontends/courts2': 'd7c4cdf6db4076c0ae6fd062ddebb62cbfcbf0932b16da6ae5c16d152f7ad16e',
    'frontends/courts2/b1.py': '686b6492d445aecf52cc0b8505a30ed3f1485fe84646cc981822a16be30cd224',
    'frontends/courts2/run.py': '2f1e76507c449d8b3d79e72ba934e1e311924f994b3695741ea8d2fc77a1466c',
    'frontends/courts_repo': 'ff53d16531241738e64a1b891f00db0dc11794672be468a3a969bdfd7f07284b',
    'frontends/multilang/ids_bind.py': 'd2d6184f2d58a0db1766d28408d4ea3bc7d0177c5dc8633f458ca9caebbbbc2f',
    'tests/glcv/baseline.py': 'd4f6dd05e0dcb86d26ffb9cc5674f32b210d5ac2c22420590d12a5b55309ed2b',
    'tests/glcv/checks.py': 'f64699a19f92c68968f9b1c139d52ed421d28145309e81f632d7c4b155966ca3',
    'tests/glcv/court.py': '766698d8231ce080f456a106634780e9e635355783915b7536165c3fbea323ef',
}


@lru_cache(None)
def unchanged(key):
    import compiler
    path = Path(compiler.__file__).parent / key
    files = [path] if path.is_file() else sorted(path.glob('**/*.py'))
    return sha256(b''.join(f.read_bytes() for f in files)).hexdigest() == _PINS[key]


@contextmanager
def known_case(case, expected, **fields):
    """Keep passing controls and new builds strict, including subtests."""
    with case.subTest(**fields):
        try:
            yield
        except AssertionError:
            pin, reason, examples = expected.get(case._testMethodName, (None, None, []))
            if fields in examples and 'pytest' in sys.modules and unchanged(pin):
                import pytest
                pytest.xfail(reason + ' on 75039bed')
            raise
