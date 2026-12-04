from collections import deque
from pathlib import Path
from typing import List, Optional

INPUT_FILE = "input_day10_aoc2023.txt"

PRETTY_CHAR_MAP = str.maketrans("7FLJ|-", "┓┏┗┛┃━")

REVERSE_DIRECTIONS = {"up": "down", "down": "up", "left": "right", "right": "left"}


class Tile:
    def __init__(self, symbol: str):
        self.symbol = symbol
        self.is_flood = False
        self.is_flood_checked = False
        self.coordinates = None

    def __repr__(self) -> str:
        if self.is_flood:
            return f"\033[46m{self.symbol}\033[00m"
        return self.symbol

    def is_boundary(self) -> bool:
        "Check if tile can be flooded"
        return self.symbol == "#"

    def set_coordinates(self, coordinates: tuple):
        """Set the tile location in 2d array"""
        self.coordinates = coordinates


class Pipe:
    def __init__(self, symbol: str) -> None:
        self.symbol = symbol
        self.directions = {"up": False, "right": False, "down": False, "left": False}
        self.distance = None
        self.is_loop = False
        self.coordinates = None
        self.open_pipe()

    def __repr__(self) -> str:
        if self.is_not_flood():
            return f"\033[41m{self.symbol}\033[00m"
        if self.is_loop:
            return f"\033[96m{self.symbol}\033[00m"
        return self.symbol

    def set_coordinates(self, coordinates: tuple) -> None:
        self.coordinates = coordinates

    def set_distance(self, distance: int) -> None:
        self.is_loop = True
        self.distance = distance

    def is_starting_point(self) -> bool:
        """Return if pipe is map start"""
        return self.symbol == "S"

    def can_connect(self, from_direction: str) -> bool:
        """Check if connection possible from specified direction"""
        return self.directions[from_direction]

    def get_open_directions(self) -> List[str]:
        """Return valid pipe directions"""
        open_directions = [
            direction for direction in self.directions if self.directions[direction]
        ]
        return open_directions

    def get_exit_direction(self, from_direction: str) -> Optional[str]:
        """Return exit direction for successful connection"""
        for direction in self.directions:
            if direction == from_direction:
                continue
            if self.directions[direction]:
                return direction

        raise ValueError("Exit not found error. There must be another end for the pipe")

    def open_pipe(self) -> None:
        """Set pipe directions open based on symbol"""

        if self.symbol == " ":
            return

        if self.symbol == "┃":
            self.directions["up"] = True
            self.directions["down"] = True
        elif self.symbol == "━":
            self.directions["right"] = True
            self.directions["left"] = True
        elif self.symbol == "┓":
            self.directions["down"] = True
            self.directions["left"] = True
        elif self.symbol == "┏":
            self.directions["right"] = True
            self.directions["down"] = True
        elif self.symbol == "┗":
            self.directions["up"] = True
            self.directions["right"] = True
        elif self.symbol == "┛":
            self.directions["up"] = True
            self.directions["left"] = True

    def set_flood_map(self) -> None:
        """Create a flood fill targeted representation"""
        self.flood_map = [[Tile(symbol=".") for i in range(3)] for j in range(3)]
        if self.symbol == "." or not self.is_loop:
            return

        self.flood_map[1][1] = Tile(symbol="#")

        for direction in self.get_open_directions():
            if direction == "up":
                self.flood_map[0][1] = Tile(symbol="#")
            elif direction == "right":
                self.flood_map[1][2] = Tile(symbol="#")
            elif direction == "down":
                self.flood_map[2][1] = Tile(symbol="#")
            elif direction == "left":
                self.flood_map[1][0] = Tile(symbol="#")

    def is_not_flood(self) -> bool:
        """Check if all tiles are not flood"""
        for line in self.flood_map:
            for tile in line:
                if tile.is_flood:
                    return False
        return True


class PipeMap:
    def __init__(self, pipes: List[List[Pipe]]) -> None:
        self.map = pipes
        self.max_x = len(pipes[0])
        self.max_y = len(pipes)
        self.set_start_pipe()
        self.largest_distance = self.set_distances()

    def get_pipe(self, coordinates: tuple) -> Pipe:
        """Return pipe instance from map based on x, y coordinates"""
        return self.map[coordinates[1]][coordinates[0]]

    def set_distances(self) -> Optional[int]:
        """Set distance from start for all connected tiles while traversing through loop"""

        start_directions = self.start_pipe.get_open_directions()
        if len(start_directions) != 2:
            raise ValueError(
                "Invalid direction count error. There should be exactly 2 ends of a pipe"
            )

        direction_1, direction_2 = start_directions
        next_pipe_1, from_direction_1 = self.get_next_connecting_pipe(
            pipe=self.start_pipe, from_direction=direction_1
        )
        next_pipe_2, from_direction_2 = self.get_next_connecting_pipe(
            pipe=self.start_pipe, from_direction=direction_2
        )
        next_pipe_1.set_distance(1)
        next_pipe_2.set_distance(1)

        for distance in range(2, 8000):
            next_pipe_1, from_direction_1 = self.get_next_connecting_pipe(
                pipe=next_pipe_1, from_direction=from_direction_1
            )
            next_pipe_2, from_direction_2 = self.get_next_connecting_pipe(
                pipe=next_pipe_2, from_direction=from_direction_2
            )

            if next_pipe_1.is_loop:
                return distance - 1

            next_pipe_1.set_distance(distance)
            next_pipe_2.set_distance(distance)

    def get_next_connecting_pipe(
        self, pipe: Pipe, from_direction: str
    ) -> Optional[tuple]:
        """Retrieve next pipe in map if connecting from set direction"""

        if not pipe.can_connect(from_direction=from_direction):
            return

        if pipe.coordinates is None:
            raise ValueError(
                "Missing coordinates error. Coordinates should be set for pipe in connection"
            )

        exit_dir = pipe.get_exit_direction(from_direction=from_direction)
        x, y = pipe.coordinates

        if exit_dir == "up" and y - 1 >= 0:
            next_pipe_xy = (x, y - 1)
        elif exit_dir == "right" and x + 1 < self.max_x:
            next_pipe_xy = (x + 1, y)
        elif exit_dir == "down" and y + 1 < self.max_y:
            next_pipe_xy = (x, y + 1)
        elif exit_dir == "left" and x - 1 >= 0:
            next_pipe_xy = (x - 1, y)
        else:
            raise ValueError("Invalid exit direction")

        next_pipe = self.get_pipe(next_pipe_xy)
        next_pipe.set_coordinates(next_pipe_xy)
        from_direction = REVERSE_DIRECTIONS[exit_dir]

        return (next_pipe, REVERSE_DIRECTIONS[exit_dir])

    def set_start_pipe(self) -> None:
        """Find and set coordinates and exits for start pipe"""

        start_xy = self.find_starting_coordinates()
        start_pipe = self.get_pipe(start_xy)
        start_pipe.set_coordinates(start_xy)
        start_pipe.set_distance(0)
        start_directions = self.get_start_directions(pipe=start_pipe)
        for direction in start_directions:
            start_pipe.directions[direction] = True
        start_pipe.set_flood_map()
        self.start_pipe = start_pipe

    def get_start_directions(self, pipe: Pipe) -> List[str]:
        """Return directions in which pipe can connect"""

        x, y = pipe.coordinates

        connecting_directions = []
        if y - 1 >= 0:
            adjacent_pipe = self.map[y - 1][x]
            if adjacent_pipe.can_connect(from_direction="down"):
                connecting_directions.append(REVERSE_DIRECTIONS["down"])
        if x + 1 < self.max_x:
            adjacent_pipe = self.map[y][x + 1]
            if adjacent_pipe.can_connect(from_direction="left"):
                connecting_directions.append(REVERSE_DIRECTIONS["left"])
        if y + 1 < self.max_y:
            adjacent_pipe = self.map[y + 1][x]
            if adjacent_pipe.can_connect(from_direction="up"):
                connecting_directions.append(REVERSE_DIRECTIONS["up"])
        if x - 1 >= 0:
            adjacent_pipe = self.map[y][x - 1]
            if adjacent_pipe.can_connect(from_direction="right"):
                connecting_directions.append(REVERSE_DIRECTIONS["right"])

        return connecting_directions

    def find_starting_coordinates(self) -> Optional[tuple]:
        """Return coordinates of start"""

        for y, line in enumerate(self.map):
            for x, pipe in enumerate(line):
                if pipe.is_starting_point():
                    return (x, y)

        raise ValueError("Starting point not found")


class FloodMap:
    def __init__(self, pipe_map: PipeMap):
        self.pipe_map = pipe_map.map
        self.max_x = pipe_map.max_x * 3
        self.max_y = pipe_map.max_y * 3
        self.create_flood_map()
        self.set_start()
        self.flood_tiles()

    def set_start(self):
        """Set up start tile for flooding"""
        self.start_tile = self.flood_map[0][0]
        self.start_tile.set_coordinates((0, 0))

    def create_flood_map(self):
        """Generate a map by transposing each pipe to a 3x3 array"""

        flood_map = []
        for line in self.pipe_map:
            flood_map.append([])
            flood_map.append([])
            flood_map.append([])
            for pipe in line:
                pipe.set_flood_map()
                flood_map[-3] += pipe.flood_map[0]
                flood_map[-2] += pipe.flood_map[1]
                flood_map[-1] += pipe.flood_map[2]

        self.flood_map = flood_map

    def flood_tiles(self):
        """Find all connecting tiles outside the boundaries"""

        tiles = deque()
        tiles.append(self.start_tile)

        while len(tiles) > 0:
            tile = tiles[0]
            tile.is_flood_checked = True
            if not tile.is_boundary():
                tile.is_flood = True
                adjacent_tiles = self.get_adjacent_tiles(tile=tile)
                new_tiles = [
                    t
                    for t in adjacent_tiles
                    if not t.is_flood_checked and t not in tiles
                ]
                tiles.extend(new_tiles)
            tiles.popleft()

    def get_tile(self, coordinates: tuple):
        """Retrieve tile from flood map using x, y coordinates"""
        return self.flood_map[coordinates[1]][coordinates[0]]

    def get_adjacent_tiles(self, tile: Tile):
        """Return adjacent valid tiles within flood map"""

        if not tile.coordinates:
            raise ValueError("Missing coordinates error. Tile coordinates are not set.")

        x, y = tile.coordinates
        tiles = []
        if y - 1 >= 0:
            coordinates = (x, y - 1)
            tile = self.get_tile(coordinates)
            tile.set_coordinates(coordinates)
            tiles.append(tile)
        if x + 1 < self.max_x:
            coordinates = (x + 1, y)
            tile = self.get_tile(coordinates)
            tile.set_coordinates(coordinates)
            tiles.append(tile)
        if y + 1 < self.max_y:
            coordinates = (x, y + 1)
            tile = self.get_tile(coordinates)
            tile.set_coordinates(coordinates)
            tiles.append(tile)
        if x - 1 >= 0:
            coordinates = (x - 1, y)
            tile = self.get_tile(coordinates)
            tile.set_coordinates(coordinates)
            tiles.append(tile)

        return tiles


def read_inputs() -> List[str]:
    """Read inputs from file"""

    with open(
        file=Path(__file__).parent / INPUT_FILE,
        mode="r",
        encoding="utf-8",
        newline="",
    ) as f:
        inputs = [prettify(pipe_map=line.strip()) for line in f]

    return inputs


def prettify(pipe_map: str) -> str:
    """Change pipe symbol for better visual clarity"""
    return pipe_map.translate(PRETTY_CHAR_MAP)


def pprint(print_map: List[List[Pipe]]) -> None:
    """Print out map in a 2D array shape"""
    for line in print_map:
        for char in line:
            print(char, end="")
        print("\n", end="")


def main() -> None:
    """Run script"""

    inputs = read_inputs()

    pipes = [[Pipe(symbol=char) for char in line] for line in inputs]

    pipe_map = PipeMap(pipes=pipes)
    flood_map = FloodMap(pipe_map=pipe_map)

    not_flood_pipes = [
        pipe for line in flood_map.pipe_map for pipe in line if pipe.is_not_flood()
    ]

    p1 = pipe_map.largest_distance
    p2 = len(not_flood_pipes)

    pprint(print_map=flood_map.pipe_map)
    print(f"Problem 1: {p1} (largest distance from Start)")
    print(f"Problem 2: {p2} (loop enclosed tile count)")


if __name__ == "__main__":
    main()
