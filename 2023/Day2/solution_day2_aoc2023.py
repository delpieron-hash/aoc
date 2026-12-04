import logging
import re
from pathlib import Path
from typing import Dict, List, Optional

logger = logging.getLogger(__name__)

INPUT_FILE = "input_day2_aoc2023.txt"

RED_LIMIT = 12
GREEN_LIMIT = 13
BLUE_LIMIT = 14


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


class GameRound:
    def __init__(self, log: str):
        self.log = log
        self.red: int = 0
        self.green: int = 0
        self.blue: int = 0
        self.process_round()

    @property
    def is_valid(self) -> bool:
        """Returns true if round is possible according to rules"""

        return (
            self.red <= RED_LIMIT
            and self.green <= GREEN_LIMIT
            and self.blue <= BLUE_LIMIT
        )

    def process_round(self):
        """Set colors and counts based on round log"""

        separator = ", "
        cube_logs = self.log.split(sep=separator)

        for cube_log in cube_logs:
            cube = parse_cube_info(cube_log)
            setattr(self, cube["color"], cube["count"])

    def __str__(self):
        return f"R:{self.red}, G:{self.green}, B:{self.blue} -> {self.is_valid}"

    def __repr__(self):
        return f"{self.log}: {('FAIL', 'OK')[self.is_valid]}"


class Game:
    def __init__(self, log: str, game_id: int, rounds: List[GameRound]):
        self.log = log
        self.game_id = game_id
        self.rounds = rounds
        self.min_cubes = {"red": 0, "green": 0, "blue": 0}
        self.set_min_required_cubes()

    @property
    def is_valid(self) -> bool:
        """Returns true if game is possible according to rules"""

        for game_round in self.rounds:
            if not game_round.is_valid:
                return False
        else:
            return True

    def set_min_required_cubes(self):
        """Set minimum required cube counts based on largest cube count of rounds"""

        for game_round in self.rounds:
            if game_round.red > self.min_cubes["red"]:
                self.min_cubes["red"] = game_round.red
            if game_round.green > self.min_cubes["green"]:
                self.min_cubes["green"] = game_round.green
            if game_round.blue > self.min_cubes["blue"]:
                self.min_cubes["blue"] = game_round.blue

    @property
    def min_cube_set_power(self):
        """Return the power of minimum required cube counts"""

        return self.min_cubes["red"] * self.min_cubes["green"] * self.min_cubes["blue"]

    def __repr__(self):
        return f"{self.game_id}: {('FAIL', 'OK')[self.is_valid]} - {list(map(str, self.rounds))}"


def process_game_log(game_log: str) -> Game:
    """Process game info from log"""

    game_meta, gameplay_info = game_log.split(": ")
    rounds = gameplay_info.split("; ")

    game_id = parse_id(game_meta)
    game_rounds = [GameRound(round_log) for round_log in rounds]
    game = Game(log=game_log, game_id=game_id, rounds=game_rounds)

    return game


def parse_id(meta_log: str) -> Optional[str]:
    """Extract game id from string log"""

    pattern = r"Game\s(\d+)"

    meta_info = re.match(pattern=pattern, string=meta_log)

    if meta_info:
        logger.debug("Successful meta info pattern match. Returning id.")
        game_id = int(meta_info.group(1))
        return game_id
    else:
        raise ValueError("Unexpected meta info pattern failure")


def parse_cube_info(cube_log: str) -> Optional[Dict[str, str]]:
    """Extract cube color and count from log string"""

    pattern = r"(\d+)\s([a-z]+)"
    cube_info = re.match(pattern=pattern, string=cube_log)

    if cube_info:
        logger.debug("Successful cube info pattern match. Returning color and count")
        cube_count = int(cube_info.group(1))
        cube_color = cube_info.group(2)
        return {"color": cube_color, "count": cube_count}

    else:
        raise ValueError("Unexpected cube info pattern failure")


def main():
    """Run script"""

    logs: List[str] = read_inputs()

    games: List[Game] = [process_game_log(log) for log in logs]

    valid_game_ids: List[int] = [game.game_id for game in games if game.is_valid]

    min_cube_sums: List[int] = [game.min_cube_set_power for game in games]

    p1 = sum(valid_game_ids)

    p2 = sum(min_cube_sums)

    print(f"Problem 1: {p1}")
    print(f"Problem 2: {p2}")


if __name__ == "__main__":
    main()
