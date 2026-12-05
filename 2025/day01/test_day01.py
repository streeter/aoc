import pytest

from .day01 import find_password


@pytest.mark.parametrize(
    "rotations,expected",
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
        [["R250", "L200"], 2],
        [["L51"], 0],
    ],
)
def test_find_password(rotations, expected):
    assert find_password(rotations) == expected
