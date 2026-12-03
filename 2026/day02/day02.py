#!/usr/bin/env -S uv run --script

from utils import read_input_lines


def sum_lengths(lines):
    return sum([len(line) for line in lines])


if __name__ == "__main__":
    lines = read_input_lines()

    # TODO
    sum_lengths(lines)
