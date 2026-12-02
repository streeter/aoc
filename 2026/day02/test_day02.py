import pytest

from day02 import multiply_least_common


@pytest.mark.parametrize(
    "input,expected",
    [
        [[], 1],
        [[1, 1, 2, 2, 3, 3], 6],
        [[1, 1, 1], 1],
        [[2, 2, 2], 2],
        [[3, 3, 1, 4, 4, 6, 6], 12],
        [[4, 2, 1, 1, 3, 3, 5, 5], 8],
        [[4, 2, 1, 1, 5, 5, 6, 6, 3], 24],
        [
            [
                "57",
                "57",
                "55",
                "57",
                "76",
                "78",
                "57",
                "45",
                "43",
                "78",
                "43",
                "76",
                "43",
                "78",
                "57",
                "45",
                "57",
                "76",
                "43",
                "43",
                "76",
            ],
            193050,
        ],
    ],
)
def test_multiply_least_common(input, expected):
    assert multiply_least_common(input) == expected
