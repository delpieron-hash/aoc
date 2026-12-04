import math
import re
from itertools import cycle
from pathlib import Path
from typing import Dict, Optional

INPUT_FILE = "input_day8_aoc2023.txt"


class NetworkPoint:
    def __init__(self, name: str, left: str, right: str):
        self.name = name
        self.left = left
        self.right = right

    def __repr__(self) -> str:
        return f"{self.name} (L:{self.left},R:{self.right})"

    def next_point(self, direction: str) -> Optional[str]:
        """Return next point name based on direction"""

        if direction == "L":
            return self.left
        elif direction == "R":
            return self.right

        raise ValueError("Unexpected direction received")


def read_inputs() -> Dict:
    """Read inputs from file"""

    with open(
        file=Path(__file__).parent / INPUT_FILE,
        mode="r",
        encoding="utf-8",
        newline="",
    ) as f:
        inputs = f.read()

    directions, network = re.split(r"\n\s*\n", string=inputs, maxsplit=2)
    network_lines = [line.strip() for line in re.split(r"\n\s*", string=network)]

    return {"directions": directions.strip(), "network": network_lines}


def parse_network_point(line: str) -> NetworkPoint:
    """Retrieve network point data from input string"""

    pattern = re.compile(r"\w+")
    point_data = pattern.findall(string=line)

    if len(point_data) != 3:
        raise ValueError(
            "Unexpected data. Something went wrong with parsing network point"
        )

    return NetworkPoint(name=point_data[0], left=point_data[1], right=point_data[2])


def count_steps(
    network: Dict, directions: str, start: str, end_letter: str
) -> Optional[int]:
    """Return the number of steps taken from network start to end"""

    current_point: NetworkPoint = network[start]

    for idx, direction in enumerate(cycle(directions)):
        current_point = network[current_point.next_point(direction)]
        if current_point.name.endswith(end_letter):
            return idx + 1


#! Brute force, doesn't work, solution not within iterable range (over 2billion)
def p2_count_steps(
    network: Dict, directions: str, start_letter: str, end_letter: str
) -> Optional[int]:
    """Return the number of steps taken from network starts to network ends"""

    current_points = [network[p] for p in network if p.endswith(start_letter)]

    for idx, direction in enumerate(cycle(directions)):
        next_steps = [p.next_point(direction=direction) for p in current_points]
        current_points = [network[point] for point in next_steps]

        if all([point.name.endswith(end_letter) for point in current_points]):
            return idx + 1


def count_cycle_length(network: Dict, directions: str, start: str) -> Optional[int]:
    """Count the steps required for point to get back to itself"""

    current_point: NetworkPoint = network[start]

    for idx, direction in enumerate(cycle(directions)):
        current_point = network[current_point.next_point(direction)]
        if current_point.name == start:
            return idx + 1


def count_steps_multiple(
    network: Dict, directions: str, start: str, end_letter: str, end_count: int = 1
) -> Optional[int]:
    """Return the number of steps taken from network start to fixed number of ends"""

    current_point: NetworkPoint = network[start]
    steps = []

    for idx, direction in enumerate(cycle(directions)):
        current_point = network[current_point.next_point(direction)]
        if current_point.name.endswith(end_letter):
            steps.append(idx + 1)
        if len(steps) == end_count:
            return steps


def main():
    """Run script"""

    inputs = read_inputs()
    directions = inputs["directions"]
    network_points = [parse_network_point(line) for line in inputs["network"]]

    network = {point.name: point for point in network_points}
    p1 = count_steps(
        network=network, directions=directions, start="AAA", end_letter="ZZZ"
    )

    a_points = [point.name for point in network_points if point.name.endswith("A")]
    # ? All cycles are 1 length based on count_multiple check
    cycle_lengths = [
        count_steps(network, directions, start=a_point, end_letter="Z")
        for a_point in a_points
    ]
    p2 = math.lcm(*cycle_lengths)

    print(f"Problem 1: {p1}")
    print(f"Problem 2: {p2}")


if __name__ == "__main__":
    main()
