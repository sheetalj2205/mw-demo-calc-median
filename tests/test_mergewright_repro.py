from calc import median


def test_median_even_length():
    assert median([4, 1, 3, 2]) == 2.5
