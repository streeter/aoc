#!/usr/bin/env -S uv run --script

import argparse
import datetime
from pathlib import Path

DAY_TEMPLATE = """#!/usr/bin/env -S uv run --script

from utils import read_input_lines


def sum_lengths(lines):
    return sum([len(line) for line in lines])


if __name__ == "__main__":
    lines = read_input_lines()

    # TODO
    sum_lengths(lines)
"""

TEST_TEMPLATE = """import pytest

from .{day_name} import sum_lengths


@pytest.mark.parametrize(
    "input,expected",
    [
        [["abc", "def"], 6],
    ],
)
def test_sum_lengths(input, expected):
    assert sum_lengths(input) == expected
"""


def parse_day(value):
    try:
        day = int(value)
        if day > 0:
            return day
    except ValueError:
        pass
    raise argparse.ArgumentTypeError("Enter a positive day number.")


def main():
    parser = argparse.ArgumentParser(description="Create a new Advent of Code day.")

    parser.add_argument(
        "-y",
        "--year",
        type=int,
        default=datetime.date.today().year,
        help="Puzzle year (defaults to the current year)",
    )

    parser.add_argument(
        "-d",
        "--day",
        type=parse_day,
        help="Puzzle day (prompts if omitted)",
    )

    args = parser.parse_args()

    day = args.day
    while day is None:
        try:
            day = parse_day(input(f"Day to create for {args.year}: "))
        except argparse.ArgumentTypeError as error:
            print(error)
        except EOFError:
            parser.error("Enter a day at the prompt or pass --day.")

    day_name = f"day{day:02d}"
    # An editable install points directly to the checkout. A wheel lives in site-packages.
    cwd = Path.cwd()
    for root in (Path(__file__).resolve().parent, cwd, *cwd.parents):
        if (root / "pyproject.toml").is_file() and (root / "create.py").is_file():
            break
    else:
        parser.error("Run create from within the Advent of Code repository.")
    day_dir = root / str(args.year) / day_name
    try:
        day_dir.mkdir(parents=True)
    except FileExistsError:
        parser.exit(1, f"{day_dir} already exists.\n")

    script = day_dir / f"{day_name}.py"
    script.write_text(DAY_TEMPLATE)
    script.chmod(0o744)
    (day_dir / f"test_{day_name}.py").write_text(
        TEST_TEMPLATE.format(day_name=day_name)
    )
    (day_dir / "input.txt").touch()
    (day_dir / "utils.py").symlink_to("../../utils.py")
    print(f"Created {day_dir}")


if __name__ == "__main__":
    main()
