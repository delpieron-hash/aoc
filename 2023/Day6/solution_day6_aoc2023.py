import re
from pathlib import Path
from typing import List

INPUT_FILE = "input_day6_aoc2023.txt"


def read_inputs() -> List[str]:
    """Read inputs from file"""

    with open(
        file=Path(__file__).parent / INPUT_FILE,
        mode="r",
        encoding="utf-8",
        newline="",
    ) as f:
        inputs = [line.strip() for line in f]

    return inputs


class Race:
    def __init__(self, time: str, distance: str):
        self.time = int(time)
        self.distance = int(distance)

    def __repr__(self) -> str:
        return f"T:{self.time}ms D:{self.distance}"

    @property
    def record_distances(self) -> List[int]:
        """Calculate all record breaking distances for each potential millisecond of acceleration"""

        distances = []
        for i in range(self.time + 1):
            distance = i * (self.time - i)
            if distance > self.distance:
                distances.append(distance)
        return distances


def parse_numbers(line: str) -> List[int]:
    """Retrieve integers from input line"""

    pattern = re.compile(r"\d+")
    nums = pattern.findall(string=line)

    return nums


def get_product(nums: List[int]) -> int:
    """Multiply all items of a list and return product"""

    result = 1
    for num in nums:
        result *= num
    return result


def main():
    """Run script"""

    inputs = read_inputs()
    times = parse_numbers(inputs[0])
    distances = parse_numbers(inputs[1])

    p1races = [Race(time, distance) for (time, distance) in zip(times, distances)]
    potential_records = [len(race.record_distances) for race in p1races]

    p2race = Race(time="".join(times), distance="".join(distances))

    p1 = get_product(potential_records)
    p2 = len(p2race.record_distances)

    print(f"Problem 1: {p1}")
    print(f"Problem 2: {p2}")


if __name__ == "__main__":
    main()
