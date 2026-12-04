"""Shared helpers for Advent of Code solutions."""

import argparse
import re
from collections.abc import Iterator
from pathlib import Path


def read_lines(
    input_src: str | Path, pattern: re.Pattern[str]
) -> Iterator[re.Match[str]]:
    """Read matching data from every line of a file

    Args:
        input_src (str | Path): Name or path of file to read.
        pattern (re.Pattern[str]): Pattern to match in every line.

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
