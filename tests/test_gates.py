import pytest
from ch02.gates import AND, NAND, OR, XOR


@pytest.mark.parametrize("x1, x2, y", [(0, 0, 0), (1, 0, 0), (0, 1, 0), (1, 1, 1)])
def test_and(x1, x2, y):
    assert AND(x1, x2) == y

@pytest.mark.parametrize("x1, x2, y", [(0, 0, 1), (1, 0, 1), (0, 1, 1), (1, 1, 0)])
def test_nand(x1, x2, y):
    assert NAND(x1, x2) == y

@pytest.mark.parametrize("x1, x2, y", [(0, 0, 0), (1, 0, 1), (0, 1, 1), (1, 1, 1)])
def test_or(x1, x2, y):
    assert OR(x1, x2) == y

@pytest.mark.parametrize("x1, x2, y", [(0, 0, 0), (1, 0, 1), (0, 1, 1), (1, 1, 0)])
def test_xor(x1, x2, y):
    assert XOR(x1, x2) == y