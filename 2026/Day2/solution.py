"""
Advent of Code 2026
Day 2

Full problem: https://adventofcode.com/2026/day/2

A: Calculate the total distance travelled by a robot on a track of
endlessly repeating colored waypoints.

B: Calculate the maximum total travel distance possible by rearranging instructions.
"""

from enum import IntEnum
from itertools import pairwise
from pathlib import Path

from aoc_helpers import parse_args, read_line

INPUT_FILE = "input.txt"
TEST_INPUT_FILE = "test_input.txt"


class ColorWaypoint(IntEnum):
    """Waypoint colors valued by their position in the repeating track."""

    o = 1
    y = 2
    g = 3
    b = 4
    v = 5
    r = 6


def get_distance(start: ColorWaypoint, end: ColorWaypoint) -> int:
    """Calculate the distance between two color waypoints.

    Args:
        start (ColorWaypoint): Color waypoint to start calculation from.
        end (ColorWaypoint): Color waypoint to get to after calculation.

    Returns:
        int: Distance from starting waypoint to end waypoint.
    """

    return end - start if end > start else end + 6 - start


def solve(instructions: str) -> tuple[int, int]:
    """Solve both parts of the puzzle for a fixed series of instructions.

    Args:
        instructions (str): Series of instructions as a string.

    Returns:
        tuple[int, int]: Part 1 and 2 solutions packed as a tuple.
    """
    start = ColorWaypoint.r

    # Problem 1
    colored_path = [ColorWaypoint[letter] for letter in instructions]
    distance = sum(get_distance(a, b) for a, b in pairwise([start] + colored_path))

    # Problem 2
    # Red starts and has the highest value, hence a descending color value order is
    # the same as always taking the farthest move from current color.
    max_colored_path = sorted([start] + colored_path, reverse=True)
    max_distance = sum(get_distance(a, b) for a, b in pairwise(max_colored_path))

    return distance, max_distance


def main(test: bool = False) -> None:
    """Main script entry point.

    Reads input, solves puzzle and prints the solution to both problem slices.

    Args:
        test (bool): Flag if solution should run on test input. False by default.

    Returns:
        None
    """
    input_src = Path(__file__).parent / (TEST_INPUT_FILE if test else INPUT_FILE)

    instructions = read_line(input_src=input_src, pattern=r"[roygbv]+").group()

    p1_distance, p2_max_distance = solve(instructions=instructions)
    print(f"Problem 1: {p1_distance}")
    print(f"Problem 2: {p2_max_distance}")


if __name__ == "__main__":
    main(test=parse_args().test)
