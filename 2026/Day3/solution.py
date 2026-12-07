"""
Advent of Code 2026
Day 3

Full problem: https://adventofcode.com/2026/day/3

A: Count grid-aligned squares on the forest map that have a tree at each corner.

B: Count squares having a tree at each corner at any rotation.
"""

import itertools
from collections.abc import Sequence
from pathlib import Path

from aoc_helpers import parse_args, read_lines

INPUT_FILE = "input.txt"
TEST_INPUT_FILE = "test_input.txt"


def solve(forest_map: Sequence[str]) -> tuple[int, int]:
    """Solve both parts of the puzzle for the given forest map.

    Args:
        forest_map (Sequence[str]): Forest grid as rows of strings. '#' marks a tree
            and '.' marks open ground.

    Returns:
        tuple[int, int]: Part 1 and 2 solutions packed as a tuple.
    """
    tree_set = {
        (row_idx, col_idx)
        for row_idx, row in enumerate(forest_map)
        for col_idx, col in enumerate(row)
        if col == "#"
    }
    aligned_squares = 0
    rotated_squares = 0

    for topleft, topright in itertools.combinations(sorted(tree_set), 2):
        delta_rows = topright[0] - topleft[0]
        delta_cols = topright[1] - topleft[1]

        if delta_cols < 1:
            continue

        bottomright = (topright[0] + delta_cols, topright[1] - delta_rows)
        bottomleft = (topleft[0] + delta_cols, topleft[1] - delta_rows)

        if bottomright in tree_set and bottomleft in tree_set:
            if delta_rows == 0:
                aligned_squares += 1
            else:
                rotated_squares += 1

    return aligned_squares, aligned_squares + rotated_squares


def main(test: bool = False) -> None:
    """Main script entry point.

    Reads input, solves puzzle and prints the solution to both problem slices.

    Args:
        test (bool): Flag if solution should run on test input. False by default.

    Returns:
        None
    """
    input_src = Path(__file__).parent / (TEST_INPUT_FILE if test else INPUT_FILE)

    forest_map = [
        row_match.group() for row_match in read_lines(input_src, pattern=r"[#.]+")
    ]

    p1, p2 = solve(forest_map=forest_map)
    print(f"Problem 1: {p1}")
    print(f"Problem 2: {p2}")


if __name__ == "__main__":
    main(test=parse_args().test)
