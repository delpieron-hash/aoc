"""Shared helpers for Advent of Code solutions."""

import argparse
import re
from collections.abc import Iterator
from pathlib import Path


def read_line(input_src: str | Path, pattern: str | re.Pattern[str]) -> re.Match[str]:
    """Read matching data from first line of a file

    Args:
        input_src (str | Path): Name or path of file to read.
        pattern (str | re.Pattern[str]): Pattern to match in the line.

    Returns:
        re.Match[str]: Data match found reading the line.

    Raises:
        ValueError: No value matches found.
    """
    pattern = re.compile(pattern)
    with open(input_src, mode="r") as f:
        line = f.readline()
        if data := re.prefixmatch(pattern, line):
            return data

        raise ValueError(f"No input data match for expected pattern: {pattern.pattern}")


def read_lines(
    input_src: str | Path, pattern: str | re.Pattern[str]
) -> Iterator[re.Match[str]]:
    """Read matching data from every line of a file

    Args:
        input_src (str | Path): Name or path of file to read.
        pattern (str | re.Pattern[str]): Pattern to match in every line.

    Returns:
        Iterator[re.Match[str]]: Iterator of data matches on lines.
    """
    with open(input_src, mode="r") as f:
        for line in f:
            if data := re.prefixmatch(pattern, line):
                yield data


def parse_args() -> argparse.Namespace:
    """Parse the command line arguments shared by all solutions.

    Returns:
        argparse.Namespace: Parsed arguments, with `test` set if `--test` was given.
    """
    parser = argparse.ArgumentParser()
    parser.add_argument("--test", help="Use the test input", action="store_true")
    return parser.parse_args()
