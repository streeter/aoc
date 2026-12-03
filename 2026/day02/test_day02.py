import pytest

from day02 import sum_lengths


@pytest.mark.parametrize(
    "input,expected",
    [
        [["abc", "def"], 6],
    ],
)
def test_sum_lengths(input, expected):
    assert sum_lengths(input) == expected
