"""Shared helpers for Advent of Code solutions."""

import argparse
import re
from collections.abc import Callable, Iterator
from pathlib import Path
from typing import TextIO

INPUT_FILE = "input.txt"
TEST_INPUT_FILE = "test_input.txt"


def read_line(text: TextIO, pattern: str | re.Pattern[str]) -> re.Match[str]:
    """Read matching data from the first line of a text stream.

    Args:
        text (TextIO): Text stream to read.
        pattern (str | re.Pattern[str]): Pattern to match in the line.

    Returns:
        re.Match[str]: Data match found reading the line.

    Raises:
        ValueError: No value matches found.
    """
    pattern = re.compile(pattern)
    line = text.readline()
    if data := re.prefixmatch(pattern, line):
        return data

    raise ValueError(f"No input data match for expected pattern: {pattern.pattern}")


def read_lines(text: TextIO, pattern: str | re.Pattern[str]) -> Iterator[re.Match[str]]:
    """Read matching data from every line of a text stream.

    Lines are read one at a time. Lines not matching the pattern are skipped.

    Args:
        text (TextIO): Text stream to read.
        pattern (str | re.Pattern[str]): Pattern to match in every line.

    Returns:
        Iterator[re.Match[str]]: Iterator of data matches on lines.
    """
    for line in text:
        if data := re.prefixmatch(pattern, line):
            yield data


def parse_args() -> argparse.Namespace:
    """Parse the test flag from command line options.

    Returns:
        argparse.Namespace: Parsed options. Test attribute True if --test called.
    """
    parser = argparse.ArgumentParser()
    parser.add_argument("--test", help="Use the test input", action="store_true")
    return parser.parse_args()


def run[T](
    solution_file: str | Path,
    parse: Callable[[TextIO], T],
    solve: Callable[[T], tuple[object, object]],
) -> None:
    """Solve the puzzle input next to a solution file and print both answers.

    Reads the input or the test input file from puzzle day's directory.

    Args:
        solution_file (str | Path): Path of the solution file.
        parse (Callable[[TextIO], T]): Parses opened input file.
        solve (Callable[[T], tuple[object, object]]): Solves parsed input and
            returns part 1 and part 2 answers as a tuple.

    Returns:
        None
    """
    input_name = TEST_INPUT_FILE if parse_args().test else INPUT_FILE
    with open(Path(solution_file).parent / input_name) as text:
        p1, p2 = solve(parse(text))

    print(f"Problem 1: {p1}")
    print(f"Problem 2: {p2}")
