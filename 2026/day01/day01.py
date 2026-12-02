#!/usr/bin/env -S uv run --script

import heapq
from collections import Counter
from functools import reduce
from operator import itemgetter

from utils import read_input_lines


def most_common(lines):
    mc = Counter(lines)

    results = mc.most_common(3)
    return [r[0] for r in results]


def multiply_most_common(lines):
    int_lies = [int(l) for l in lines]

    common = most_common(int_lies)

    return reduce(lambda x, y: x * y, common, 1)


def least_common(lines):
    mc = Counter(lines)

    results = heapq.nsmallest(3, mc.items(), key=itemgetter(1))

    return [r[0] for r in results]


def multiply_least_common(lines):
    int_lies = [int(l) for l in lines]

    common = least_common(int_lies)

    return reduce(lambda x, y: x * y, common, 1)


if __name__ == "__main__":
    lines = read_input_lines(func=int)

    print(f"most common: {multiply_most_common(lines)}")

    print(f"least common: {multiply_least_common(lines)}")
