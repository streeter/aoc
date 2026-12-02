import pytest

from day01 import sum_lengths


@pytest.mark.parametrize(
    "input,expected",
    [
        [
            [
                "L68",
                "L30",
                "R48",
                "L5",
                "R60",
                "L55",
                "L1",
                "L99",
                "R14",
                "L82",
            ],
            3,
        ],
    ],
)
def test_sum_lengths(input, expected):
    assert sum_lengths(input) == expected
