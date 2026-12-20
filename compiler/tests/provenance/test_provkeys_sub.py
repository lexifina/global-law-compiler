import pytest

from compiler.ids.canon import IdentityError
from compiler.provenance import provkeys as pk


@pytest.mark.parametrize("unit,label,step", [
    ("par", "(2)", "par:2"), ("par", "2.", "par:2"), ("par", "§ 1er.", "par:1"), ("par", "1 -", "par:1"),
    ("par", "(1^1)", "par:1-1"), ("par", "1-bis.", "par:1-bis"), ("pt", "1°", "pt:1"), ("pt", "1.º", "pt:1"), ("pt", "3)", "pt:3"),
    ("let", "b)", "let:b"), ("let", "(c)", "let:c"), ("let", "A.", "let:A"), ("rom", "II.-", "rom:II"),
    ("rom", "(iv)", "rom:iv"), ("par", "２", "par:2"), ("let", "ロ", "let:ロ"), ("let", "ب-", "let:ب"),
])
def test_sub_step_printed(unit, label, step):
    assert pk.sub_step(unit, label) == (step, ())


def test_sub_step_counted_is_positional():
    assert pk.sub_step("ind", counted=3) == ("ind:_3", ("positional",))
    assert pk.sub_step("hd") == ("hd", ())


@pytest.mark.parametrize("args", [("art", "1"), ("par", "()"), ("par", "a/b"), ("ind",), ("par", None)])
def test_sub_step_refuses(args):
    with pytest.raises(IdentityError):
        pk.sub_step(*args) if len(args) > 1 else pk.sub_step(args[0])


def test_sub_step_refuses_label_and_count():
    with pytest.raises(IdentityError):
        pk.sub_step("ind", "-", counted=1)
    with pytest.raises(IdentityError):
        pk.sub_step("ind", counted=0)


def test_sub_key_and_address():
    p = pk.provision_key(5)
    assert pk.sub_key(p, ["par:2", "let:b"]) == p + "/par:2/let:b"
    h = "ab" * 32
    assert pk.sub_key(p, ["ind:_1"], h) == p + "/ind:_1~b" + h[:12]
    a = pk.address("hr", "eli:sluzbeni/2013/12/1", "art:3")
    assert pk.sub_address(a, ["par:1"]) == a + "/par:1"
    with pytest.raises(IdentityError):
        pk.sub_key(p + "/par:1", ["let:a"])
    with pytest.raises(IdentityError):
        pk.sub_key(p, [])
