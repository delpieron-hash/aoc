"""
Advent of Code 2026
Day 1

Full problem: https://adventofcode.com/2026/day/1

A: Calculate the product of the 3 most commonly occurring IDs.

B: Calculate the product of the 3 least commonly occurring IDs.
"""

from collections import Counter
from collections.abc import Iterable, Iterator
from math import prod
from typing import TextIO

from aoc_helpers import read_lines, run


def parse(text: TextIO) -> Iterator[int]:
    """Parse the item IDs from the puzzle input.

    IDs are read lazily, one line at a time.

    Args:
        text (TextIO): Puzzle input as a text stream.

    Returns:
        Iterator[int]: Item IDs in input order.
    """
    return (int(num.group()) for num in read_lines(text, pattern=r"\d+"))


def solve(ids: Iterable[int]) -> tuple[int, int]:
    """Solve both parts of the puzzle for the given item IDs.

    Args:
        ids (Iterable[int]): Item IDs parsed from input.

    Returns:
        tuple[int, int]: Part 1 and 2 solutions packed as a tuple.

    Raises:
        ValueError: If the puzzle cannot be solved due to distribution of IDs.
    """
    id_counts_ranked = Counter(ids).most_common()
    ids_ranked_by_count = [item_id for item_id, _ in id_counts_ranked]

    # Validate input dataset
    item_count = 3
    if len(id_counts_ranked) <= item_count:
        raise ValueError(
            f"Need more than {item_count} distinct IDs (got {len(id_counts_ranked)})."
        )

    if id_counts_ranked[item_count - 1][1] == id_counts_ranked[item_count][1]:
        raise ValueError(
            f"Cannot determine most frequent {item_count} items unequivocally."
        )

    if id_counts_ranked[-item_count - 1][1] == id_counts_ranked[-item_count][1]:
        raise ValueError(
            f"Cannot determine least frequent {item_count} items unequivocally."
        )

    # Problem 1
    most_common_product = prod(ids_ranked_by_count[:item_count])

    # Problem 2
    least_common_product = prod(ids_ranked_by_count[-item_count:])

    return most_common_product, least_common_product


if __name__ == "__main__":
    run(__file__, parse, solve)
