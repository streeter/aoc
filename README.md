# aoc

[Advent of Code](https://adventofcode.com/) solutions organized by year and day.

Log in to Advent of Code with GitHub.

## Set up

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), then run
the following from the repository root. uv selects Python 3.12 or newer and
installs the locked dependencies in `.venv`.

```sh
uv sync
```

## Work on a puzzle

Create the starter script, test, and empty input file for a new day. Choose a day
whose directory does not already exist.

```sh
uv run create.py --year 2026 --day 1
```

Save your puzzle input in the day's `input.txt`, then run the solution from that
directory so it can find the input.

```sh
cd 2026/day01
uv run day01.py
```

From the repository root, run all tests or target a single day.

```sh
uv run pytest
uv run pytest 2026/day01
```
