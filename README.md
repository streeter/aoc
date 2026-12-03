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

From anywhere in the repository, run the generator and enter the day when
prompted. It creates the starter script, test, and empty input file under the
current year, even when you run it from an older year's directory.

```sh
uv run create
```

Use `--year` to choose another year or `--day` to skip the prompt, for example
`uv run create --year 2025 --day 3`.

Save your puzzle input in the new day's `input.txt` and run the solution from
that directory. For 2026 Day 1, start at the repository root.

```sh
cd 2026/day01
uv run day01.py
```

From the repository root, run all tests or target a single day.

```sh
uv run pytest
uv run pytest 2026/day01
```

## Lint and format

From the repository root, apply Ruff's safe lint fixes and format the code.

```sh
uv run ruff check .
uv run ruff format .
```

To check without editing files, run `uv run ruff check --no-fix .` and
`uv run ruff format --check .`.
