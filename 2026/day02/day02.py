#!/usr/bin/env -S uv run --script

from collections import Counter

from utils import Scanner, read_input_lines

COLORS = "roygbv"


def travel_distance(program):
    current = 0  # Start at red
    total = 0

    for color in program:
        target = COLORS.index(color)
        steps = (target - current) % 6 or 6
        total += steps
        current = target

    return total


def farthest_distance(program):
    colors = COLORS
    counts = Counter(program)
    current = 0  # Start at red
    total = 0

    for color in "rvbgyo":
        copies = counts[color]
        if copies == 0:
            continue

        target = colors.index(color)
        first_move = (target - current) % 6 or 6
        total += first_move + 6 * (copies - 1)
        current = target

    return total


if __name__ == "__main__":
    lines = read_input_lines()

    distance = travel_distance(lines[0])
    print(f"distance {distance}")

    distance = farthest_distance(lines[0])
    print(f"distance {distance}")
