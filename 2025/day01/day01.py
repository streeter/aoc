#!/usr/bin/env -S uv run --script

from utils import read_input_lines


def find_password(lines):
    position = 50
    password = 0
    for rotation in lines:
        distance = int(rotation[1:])
        if rotation[0] == "L":
            distance = -distance
        position = (position + distance) % 100
        if position == 0:
            password += 1
    return password


if __name__ == "__main__":
    lines = read_input_lines()

    print(find_password(lines))
