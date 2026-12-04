import multiprocessing
import re
from pathlib import Path
from typing import Generator, List

INPUT_FILE = "test_input_day12_aoc2023.txt"

NUM_CORES = multiprocessing.cpu_count()

OPERATIONAL = "0"
DAMAGED = "1"
UNKNOWN = "?"

DAMAGED_PATTERN = re.compile(pattern=r"1+")

BINARY_TRANSFORM = str.maketrans({"#": "1", ".": "0"})


def read_inputs() -> List["SpringRow"]:
    """Read inputs from file"""

    with open(
        file=Path(__file__).parent / INPUT_FILE,
        mode="r",
        encoding="utf-8",
        newline="",
    ) as f:
        spring_rows = []
        for line in f:
            (*spring_groups,) = map(int, re.findall(pattern=r"\d+", string=line))
            springline = line.split(" ")[0].strip()
            bin_springline = springline.translate(BINARY_TRANSFORM)
            spring_row = SpringRow(
                springline=bin_springline, spring_groups=spring_groups
            )
            spring_rows.append(spring_row)

    return spring_rows


def create_arrangements(length: int, g_limit: int) -> Generator:
    """Create all possible arrangements that contain the specified number of damaged gears"""

    for i in range(2**length):
        binary_repr = f"{i:0{length}b}"
        if binary_repr.count(DAMAGED) != g_limit:
            continue

        yield binary_repr


class SpringRow:
    def __init__(self, springline: str, spring_groups: List[int]) -> None:
        self.unknown_positions = [
            i for i, _ in enumerate(springline) if springline[i] == UNKNOWN
        ]
        self.springline = springline
        self.springs = [spring for spring in springline]
        self.spring_groups = spring_groups
        self.gear_to_find = sum(spring_groups) - springline.count(DAMAGED)

    def __repr__(self) -> str:
        return (
            f"""{(self.springline)} | [{",".join(map(str, self.spring_groups))}] """
            f"""| G: {self.gear_to_find}  """
            f"""| ?:{len(self.unknown_positions)} -> {pow(2, len(self.unknown_positions))} """
        )


def count_p1_arrangements(item: SpringRow) -> int:
    """
    Count the number of matching arrangements based on spring positions with unknown status.

    Args:
        item (SpringRow): The SpringRow object containing the unknown positions and springline.

    Returns:
        int: The count of matching arrangements.
    """

    count = 0

    # Generate all possible arrangements for the unknown positions
    for arrangement in create_arrangements(
        len(item.unknown_positions), item.gear_to_find
    ):
        # Assign the arrangement to the unknown positions
        for idx, position in enumerate(item.unknown_positions):
            item.springs[position] = arrangement[idx]

        # Check if the arrangement matches the spring groups
        if [
            match.end() - match.start()
            for match in DAMAGED_PATTERN.finditer("".join(item.springs))
        ] == item.spring_groups:
            count += 1

    return count


def collect_p1_arrangements(row: SpringRow) -> int:
    """"""

    arrangement_count = 0

    springs = row.springline

    groups = row.spring_groups

    length = len(springs)

    current_groups = []

    i = 0

    while i < length:
        if springs[i] == DAMAGED:
            if i == 0:
                current_groups.append(1)
            elif springs[i - 1] == DAMAGED:
                current_groups[-1] += 1
            else:
                current_groups.append(1)

            i += 1

        elif springs[i] == UNKNOWN:
            # close previous group and check if it fits
            if current_groups:
                if all([num == groups[idx] for idx, num in enumerate(current_groups)]):
                    i += 1
                else:
                    break

        if current_groups == groups:
            arrangement_count += 1

    return arrangement_count


def count_valid_arrangements(
    checked_chars: List[str],
    next_chars: List[str],
    control_groups: List[int],
    current_groups: List,
) -> int:
    current_count = 0

    for idx, char in enumerate(next_chars):
        if char == DAMAGED:
            if len(checked_chars) == 0:
                current_groups.append(1)
            elif checked_chars[-1] == DAMAGED:
                current_groups[-1] += 1
            else:
                current_groups.append(1)

            checked_chars.append(char)
            next_chars = next_chars[idx + 1 :]
        elif char == OPERATIONAL:
            checked_chars.append(char)
            next_chars = next_chars[idx + 1 :]
            if current_groups and not all(
                [
                    curr == control
                    for curr, control in zip(current_groups, control_groups)
                ]
            ):
                return current_count

        elif char == UNKNOWN:
            checked = checked_chars + next_chars[:idx]
            try:
                remaining = next_chars[idx + 1 :]
            except IndexError:
                remaining = []
            currently_accumulated = [num for num in current_groups]

            # Check if unknown is damaged
            unchecked = [DAMAGED] + remaining
            current_count += count_valid_arrangements(
                checked_chars=checked,
                next_chars=unchecked,
                control_groups=control_groups,
                current_groups=currently_accumulated,
            )

            # Count if unknow is operational
            unchecked = [OPERATIONAL] + remaining
            current_count += count_valid_arrangements(
                checked_chars=checked,
                next_chars=unchecked,
                control_groups=control_groups,
                current_groups=current_groups,
            )

    else:
        if all(
            [curr == control for curr, control in zip(current_groups, control_groups)]
        ):
            current_count += 1
        return current_count


def main():
    """Run script"""

    spring_rows = read_inputs()

    for spring_row in spring_rows:
        arr = count_valid_arrangements(
            [], spring_row.springs, spring_row.spring_groups, []
        )
        print(arr)

    # with ProcessPoolExecutor(max_workers=NUM_CORES) as executor:
    #     results = executor.map(count_p1_arrangements, spring_rows)

    # p1 = sum(results)
    # print(f"Problem 1: {p1}")
    # # p2 = part2(inputs)

    # print(f"Problem 2: {p2}")


if __name__ == "__main__":
    main()
