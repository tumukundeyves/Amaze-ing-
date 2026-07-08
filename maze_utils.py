from .maze import Maze, MazeCell
from typing import Optional


def next_coordinates(curr: MazeCell, direction: str,
                     maze: Maze) -> Optional[tuple[int, int]]:
    next_x = curr.x
    next_y = curr.y
    if (direction == "S"):
        next_y = next_y + 1
    if (direction == "N"):
        next_y = next_y - 1
    if (direction == "E"):
        next_x = next_x + 1
    if (direction == "W"):
        next_x = next_x - 1
    if (next_x < 0 or next_y < 0 or next_y >= maze.height
            or next_x >= maze.width):
        return (None)
    return (next_x, next_y)


def remove_wall(current: MazeCell, next_cell: MazeCell,
                direction: str) -> None:
    if direction == "N":
        current.N = False
        next_cell.S = False
    elif direction == "S":
        current.S = False
        next_cell.N = False
    elif direction == "E":
        current.E = False
        next_cell.W = False
    elif direction == "W":
        current.W = False
        next_cell.E = False


def char_pattern_to_coordinates(pattern: list[str], mid_x: int, mid_y: int,
                                active_char: str = "#"
                                ) -> list[tuple[int, int]]:
    coords = []

    center_x = len(pattern[0]) // 2
    center_y = len(pattern) // 2

    for y, row in enumerate(pattern):
        for x, char in enumerate(row):
            if char == active_char:
                dx = x - center_x
                dy = y - center_y
                coords.append((mid_x+dx, mid_y + dy))
    return coords


def make_pattern(maze: Maze, needed_cells: list[tuple[int, int]]) -> Maze:

    if maze.height <= 8 or maze.width <= 10:
        maze.pattern_error = "Can't draw the 42 pattern: the maze is too small"
        return maze
    if maze.start in needed_cells or maze.end in needed_cells:
        maze.pattern_error = ("Can't draw the 42 pattern:" +
                              "the start or end are in the way")
        return maze
    for coords in needed_cells:
        maze.grid[coords[1]][coords[0]].visit()
    return maze
