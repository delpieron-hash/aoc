"""
Advent of Code 2026
Day 1

Full problem: https://adventofcode.com/2026/day/1

A: Calculate the product of the 3 most commonly occurring IDs.

B: Calculate the product of the 3 least commonly occurring IDs.
"""

import argparse
import re
from collections import Counter
from collections.abc import Iterator
from math import prod
from pathlib import Path

INPUT_FILE = "input.txt"
TEST_INPUT_FILE = "test_input.txt"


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


def main(test: bool = False) -> None:
    """Main script entry point.

    Reads input, solves puzzle and prints the solution to both problem slices.

    Args:
        test (bool): Flag if solution should run on test input. False by default.

    Returns:
        None

    Raises:
        ValueError: If the puzzle cannot be solved due to distribution of IDs.
    """

    input_src = Path(__file__).parent / (TEST_INPUT_FILE if test else INPUT_FILE)

    integers = re.compile(r"\d+")
    numbers = (
        int(num.group()) for num in read_lines(input_src=input_src, pattern=integers)
    )

    id_counts = Counter(numbers)
    id_counts_ranked = id_counts.most_common()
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
    print(f"Problem 1: {most_common_product}")

    # Problem 2
    least_common_product = prod(ids_ranked_by_count[-item_count:])
    print(f"Problem 2: {least_common_product}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--test", help="Use the test input", action="store_true")
    args = parser.parse_args()

    main(test=args.test)
