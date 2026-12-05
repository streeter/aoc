import pytest

from .day02 import farthest_distance, travel_distance


@pytest.mark.parametrize(
    "program,expected",
    [
        ["r", 6],
        ["o", 1],
        ["roygbv", 11],
        ["vbgyor", 30],
        ["vvvvvv", 35],
    ],
)
def test_travel_distance(program, expected):
    assert travel_distance(program) == expected


@pytest.mark.parametrize(
    "program,expected",
    [
        ["r", 6],
        ["o", 1],
        ["rybryb", 32],  # rrbbyy
        ["vrvbvg", 33],
        ["groovyyoyo", 55],
        ["roygbvroygbvroygbv", 103],
    ],
)
def test_farthest_distance(program, expected):
    assert farthest_distance(program) == expected, program
