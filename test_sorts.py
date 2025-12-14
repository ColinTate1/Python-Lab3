## Use file to complete the 'Testing in pytest' task ##
def simple_function(a, b, c):
    if a is None:
        raise ValueError("A cannot be none")
    if isinstance(a, str):
        return f'Hello {a}!'
    if b < 0:
        return abs(b)
    if (c % 2) == 0:
        return 2

    return a + b + c


def test_a_none():
    try:
        simple_function(None, 1, 1)
    except ValueError:
        return True
    assert False


def test_b_neg():
    assert simple_function(0, -5, 0) == 5


def test_c_div_2():
    assert simple_function(0, 0, 4) == 2


def test_addition():
    assert simple_function(7, 5, 9) == 21