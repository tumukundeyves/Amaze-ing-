import random
from .maze import Maze, MazeCell
from .maze_utils import next_coordinates, remove_wall


def maze_grid(width: int, height: int, start: tuple[int, int],
              end: tuple[int, int], is_perfect: bool) -> Maze:
    grid = []
    j = 0
    while j < height:
        row = []
        i = 0
        while i < width:
            row.append(MazeCell(i, j))
            i += 1
        grid.append(row)
        j += 1
    maze = Maze(grid, width, height, start, end, is_perfect)
    return maze


def depth_first(maze: Maze) -> tuple[Maze, list[str]]:
    stack = []
    current_cell = maze.grid[maze.start[1]][maze.start[0]]
    current_cell.visit()
    path = []
    is_solved = 0

    while True:
        directions = ["N", "E", "S", "W"]
        random.shuffle(directions)

        moved = False

        for direction in directions:
            next_xy = next_coordinates(current_cell, direction, maze)
            if not next_xy:
                continue

            next_cell = maze.grid[next_xy[1]][next_xy[0]]

            if not next_cell.visited:
                remove_wall(current_cell, next_cell, direction)
                stack.append(current_cell)
                current_cell = next_cell
                current_cell.visit()
                if not is_solved:
                    path.append(direction)
                if current_cell == maze.grid[maze.end[1]][maze.end[0]]:
                    is_solved = 1
                moved = True
                break

        if not moved:
            if not is_solved and path:
                path.pop()
            if stack:
                current_cell = stack.pop()
            else:
                break

    return maze, path
