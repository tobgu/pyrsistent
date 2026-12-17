from pyrsistent import get_in, m, v


def test_get_in():
    assert get_in(['a', 1], m(a=v(1, 2, 3))) == 2
