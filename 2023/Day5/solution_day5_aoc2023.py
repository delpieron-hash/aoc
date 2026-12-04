import re
from pathlib import Path
from typing import Dict, List, Optional

INPUT_FILE = "input_day5_aoc2023.txt"


class UnitRange:
    def __init__(self, source, length):
        self.source_start = source
        self.length = length

    def __repr__(self) -> str:
        return f"{self.source_start}-{self.source_start + self.length}"

    def is_in_range(self, num: int) -> bool:
        return self.source_start <= num < self.source_start + self.length


class MapRange(UnitRange):
    def __init__(self, source, destination, length):
        super().__init__(source=source, length=length)
        self.destination_start = destination

    def __repr__(self) -> str:
        return (
            f"{self.source_start}-{self.source_start + self.length} to "
            f"{self.destination_start}-{self.destination_start + self.length}"
        )

    def translate(self, num: int) -> Optional[int]:
        """Return destination number for input number if within source range"""
        if self.source_start <= num < self.source_start + self.length:
            return num - self.source_start + self.destination_start

    def reverse_translate(self, num: int) -> Optional[int]:
        """Return source number for input number if within destination range"""
        if self.destination_start <= num < self.destination_start + self.length:
            return num - self.destination_start + self.source_start


def read_input_maps() -> Dict[str, List]:
    """Read separate input sections from file"""

    input_maps = {}

    with open(
        file=Path(__file__).parent / INPUT_FILE,
        mode="r",
        encoding="utf-8",
        newline="",
    ) as f:
        input_text = f.read()
        sections = re.split("\n\s*\n", input_text)

        for section in sections:
            lines = section.strip().split("\n")

            if section.startswith("seeds"):
                header = "seeds"
                values = parse_nums(lines[0])
            else:
                header = re.split("\s+", lines[0])[0].strip()
                values = [parse_range(parse_nums(line.strip())) for line in lines[1:]]

            input_maps[header] = values

    return input_maps


def parse_nums(text: str) -> List[int]:
    """Retrieve numbers from a string"""

    pattern = re.compile(r"\d+")
    return [int(num) for num in pattern.findall(string=text)]


def parse_range(nums: List[int]) -> MapRange:
    """Return a range instace from number inputs"""

    if len(nums) != 3:
        return

    return MapRange(source=nums[1], destination=nums[0], length=nums[2])


MAPS = read_input_maps()
SEEDS = MAPS["seeds"]
SEED_RANGES = [
    UnitRange(source=SEEDS[i], length=SEEDS[i + 1]) for i in range(0, len(SEEDS), 2)
]


def convert_number(num: int, trans_map: List[MapRange]) -> int:
    """Convert number pursuant to translation map"""

    for map_range in trans_map:
        value = map_range.translate(num=num)
        if value:
            return value

    # Destination equals source for unmapped numbers
    return num


def reverse_convert_number(num: int, trans_map: List[MapRange]) -> int:
    """Convert number backwards pursuant to translation map"""

    for map_range in trans_map:
        value = map_range.reverse_translate(num=num)
        if value:
            return value

    # Source equals destination for unmapped numbers
    return num


def seed_to_location(seed: int) -> int:
    """Convert seed number to location using all translation maps"""

    current_value = seed
    for key in [
        "seed-to-soil",
        "soil-to-fertilizer",
        "fertilizer-to-water",
        "water-to-light",
        "light-to-temperature",
        "temperature-to-humidity",
        "humidity-to-location",
    ]:
        current_value = convert_number(num=current_value, trans_map=MAPS[key])

    return current_value


def location_to_seed(location: int) -> int:
    """Convert location number to seed number using all translation maps"""

    current_value = location
    for key in [
        "humidity-to-location",
        "temperature-to-humidity",
        "light-to-temperature",
        "water-to-light",
        "fertilizer-to-water",
        "soil-to-fertilizer",
        "seed-to-soil",
    ]:
        current_value = reverse_convert_number(num=current_value, trans_map=MAPS[key])

    return current_value


def find_smallest_seeded_location(limit: int = 10000000) -> Optional[int]:
    """Return smallest location with valid seed"""

    for i in range(limit):
        seed = location_to_seed(location=i)
        if any([r.is_in_range(seed) for r in SEED_RANGES]):
            return i


def main():
    """Run script"""

    seeds = MAPS["seeds"]

    locations = [seed_to_location(seed=seed) for seed in seeds]

    p1 = min(locations)
    p2 = find_smallest_seeded_location(limit=p1)

    print(f"Problem 1: {p1}")
    print(f"Problem 2: {p2}")


if __name__ == "__main__":
    main()
