import re
from collections.abc import Callable
from typing import TypeVar

from ordered_set import OrderedSet

T = TypeVar("T")


def read_input_lines(name="input.txt", func=None) -> list[str]:
    with open("input.txt", "r") as fp:
        if func:
            return [func(l.strip()) for l in fp]
        else:
            return [l.strip() for l in fp]


class Matrix(list):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    def __str__(self):
        return (
            "[\n"
            + "\n".join(
                ["[\t" + ",\t".join([f'"{col}"' for col in row]) + "]" for row in self]
            )
            + " ]"
        )


def lmap(func, *iterables):  # thanks dps
    return list(map(func, *iterables))


def chars(input: str, pattern=r"[A-Za-z0-9]+?") -> list[str]:
    return list(OrderedSet(re.findall(pattern, input)))


def ints(input: str) -> list[int]:  # thanks dps
    # find numbers, with a potential negative sign
    return lmap(int, chars(input, pattern=r"-?\d+"))


def read_lines_as_matrix(lines: list[str]) -> list[list[str]]:
    return Matrix([[c for c in line.strip()] for line in lines if line.strip()])


def format_lines_as_numbers(lines):
    # group lines into lists
    number_lines = [line.strip() for line in lines if line.strip()]
    return [[int(num) for num in line.split()] for line in number_lines]


def split_and_cast(
    seq: str, sep: str | None = None, cast: Callable[[str], T] = int
) -> list[T]:
    return [cast(item) for item in seq.split(sep=sep)]


def middle_of_list(seq: list[T]) -> T:
    middle = round((len(seq) - 1) / 2)

    return seq[middle]


class Scanner:
    """Walk a string with `offset` pointing to the next character to read.

    Patterns can be regex strings or compiled expressions. A failed scan
    returns None and leaves the offset in place. A successful scan can return
    an empty string, as when scan_to finds its delimiter at the current offset.

    >>> scanner = Scanner("red,blue")
    >>> scanner.scan_to(",")
    'red'
    >>> scanner.get()
    ','
    >>> scanner.rest()
    'blue'
    """

    def __init__(self, src):
        self.src = src
        self.offset = 0
        self._match_history = None

    def eos(self):
        return self.offset >= len(self.src)

    def eol(self):
        """Recognize end of input or the first character of a line ending."""
        if self.eos():
            return True
        p = self.peek(2)
        if p == "\r\n" or p.startswith("\r"):
            return True

        return p.startswith("\n") and (
            self.offset == 0 or self.src[self.offset - 1] != "\r"
        )

    def peek(self, length=1):
        """Return up to length characters and keep the offset in place."""
        return self.src[self.offset : self.offset + length]

    def get(self, length=1):
        """Consume up to length characters, stopping at the end of input."""
        s = self.peek(length)
        self.offset += len(s)
        return s

    def _check(
        self,
        pattern,
        flags,
        consume=False,
        search_func="match",
        consume_match=True,
    ):
        if self.src is None:
            raise ValueError("Scanner called with no string set")

        if isinstance(pattern, str):
            regex = re.compile(pattern, flags)
        else:
            regex = pattern

        try:
            func = getattr(regex, search_func)
        except AttributeError:
            raise ValueError(
                f"Object passed as 'pattern' to scan/check/skip does not implement a {search_func} method"
            )

        m = func(self.src, self.offset)

        substr = None
        substr_len = None
        match_pos = None

        if m:
            # A forward search includes the text between the cursor and the match.
            # scan_to consumes that prefix, while scan_until also consumes the match.
            match_pos = self.offset
            substr = (
                "" if m.start(0) == match_pos else self.src[self.offset : m.start(0)]
            )
            if consume_match:
                substr += m.group(0)
            substr_len = len(substr)

        if consume and m:
            self.offset = match_pos + substr_len

        return substr

    def check(self, pattern, flags=0):
        """Return the match at the current offset, leaving the offset in place."""
        return self._check(pattern, flags)

    def exists(self, pattern, flags=0):
        """Look for a match anywhere in the remaining text without consuming it."""
        return (
            self._check(pattern, flags, consume=False, search_func="search") is not None
        )

    def scan_to(self, pattern, flags=0):
        """Consume and return the text before the next match."""
        return self._check(
            pattern, flags, consume=True, consume_match=False, search_func="search"
        )

    def scan_until(self, pattern, flags=0):
        """Consume and return the text through the end of the next match."""
        return self._check(pattern, flags, consume=True, search_func="search")

    def scan(self, pattern, flags=0):
        """Consume and return a match starting at the current offset."""
        return self._check(pattern, flags, consume=True)

    def _match(self, strict=True):
        # These accessors require a recorded match. The base scanner never records one.
        if self._match_history:
            return self._match_history[-1]
        else:
            if strict:
                raise RuntimeError("No matches recorded")
        return None

    def matched(self):
        return self._match()["matchinfo"] is not None

    def _matched_exception(self):
        if not self.matched():
            raise RuntimeError(
                "Cannot access match information: most recent match failed"
            )

    def match(self):
        self._matched_exception()
        return self._match()["text"]

    def match_len(self):
        self._matched_exception()

        return self._match()["len"]

    def match_pos(self):
        self._matched_exception()
        return self._match()["index"]

    def _match_info(self, strict=True):
        m = self._match()["matchinfo"]
        if m is None and strict:
            self._matched_exception()
        return m

    def match_info(self):
        return self._match_info(True)

    def skip(self, pattern, flags=0):
        """Consume a match at the current offset and return its length, or None on failure."""
        m = self._check(pattern, flags, consume=True)
        return None if m is None else len(m)

    def skip_whitespace(self, n=None, multiline=True):
        """Skip up to n whitespace characters and return the count.

        By default, consume all leading whitespace, including line endings.
        Set multiline=False to consume only spaces and tabs.
        """
        chars = r"\s" if multiline else "[\b\f\t ]"
        chars += "+" if n is None else f"{{,{n}}}"
        skipped = self.skip(chars)
        return 0 if skipped is None else skipped

    def rest(self):
        """Return the unread suffix, leaving the offset in place."""
        return self.src[self.offset :]


def bundles(inp):
    """
    Generator to turn input array from file with multi-line sequences divided by
    blank lines into something you can loop over.
    e.g.
    ```
    input = [i.strip() for i in open("input.txt","r").readlines()]

    max([sum(map(int, line)) for line in bundles(inp)])
    ```
    """
    r = []
    for line in inp:
        if line == "":
            yield r
            r = []
        else:
            r.append(line)
    yield (r)
