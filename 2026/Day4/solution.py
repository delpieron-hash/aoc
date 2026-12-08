"""
Advent of Code 2026
Day 4

Full problem: https://adventofcode.com/2026/day/4

A: Sum the shortest repeating pattern lengths of every barcode.

B: Find the shortest repeating pattern length for a single, giant barcode.
"""

from collections.abc import Iterable
from typing import TextIO

from aoc_helpers import read_lines, run


def parse(text: TextIO) -> Iterable[str]:
    """Parse the barcodes line by line.

    A barcode can consist of any of the six colors: red (r), orange (o), yellow (y),
    green (g), blue (b), violet (v) and the wildcard question mark (?).

    Args:
        text (TextIO): A group of barcodes, one per line.

    Yields:
        str: Matched barcode string.
    """
    for row_match in read_lines(text, pattern=r"[roygbv?]+"):
        yield row_match.group()


def find_min_pattern_length(barcode: str) -> int:
    """Find the length of the shortest repeating pattern that reproduces the barcode.

    Text to match may include "?" wildcards. If no shorter pattern is found,
    return the length of the input string itself.

    Args:
        barcode (str): Input text to match with repeating pattern.

    Returns:
        int: Length of shortest matching pattern.
    """
    for length in range(1, len(barcode)):
        slices = (barcode[i::length] for i in range(length))
        if all(len(set(substr) - {"?"}) <= 1 for substr in slices):
            return length

    return len(barcode)


def solve(barcodes: Iterable[str]) -> tuple[int, int]:
    """Solve both parts of the puzzle for the given set of barcodes.

    Args:
        barcodes (Iterable[str]): Collection of barcodes to find patterns for.

    Returns:
        tuple[int, int]: Part 1 and 2 solutions packed as a tuple.
    """
    barcode_list = list(barcodes)
    single_barcode = "".join(barcode_list)

    # Problem 1
    min_barcode_patterns_total = sum(
        find_min_pattern_length(barcode=b) for b in barcode_list
    )

    # Problem 2
    single_barcode_pattern_len = find_min_pattern_length(barcode=single_barcode)

    return min_barcode_patterns_total, single_barcode_pattern_len


if __name__ == "__main__":
    run(__file__, parse, solve)
