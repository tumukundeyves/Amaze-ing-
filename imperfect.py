from .maze import Maze, MazeCell
import random


def check_closed_sides(cell: MazeCell) -> list[tuple[str, int, int]]:
    closed_sides = []
    if cell.W:
        closed_sides.append(("W", -1, 0))
    if cell.E:
        closed_sides.append(("E", 1, 0))
    if cell.S:
        closed_sides.append(("S", 0, 1))
    if cell.N:
        closed_sides.append(("N", 0, -1))
    return closed_sides


def check_protected_cell(cell: MazeCell,
                         protected_cells: list[tuple[int, int]]) -> bool:
    if (cell.x, cell.y) in protected_cells:
        return True
    return False


def recalculate_path(maze: Maze) -> list[str]:
    start = maze.start
    end = maze.end

    queue: list[tuple[int, int]] = [start]
    visited: list[tuple[int, int]] = [start]

    parent: dict[tuple[int, int], tuple[tuple[int, int], str]] = {}

    while queue:
        x, y = queue.pop(0)

        if (x, y) == end:
            break

        cell = maze.grid[y][x]
        directions = [
            ("N", (x, y - 1), cell.N),
            ("S", (x, y + 1), cell.S),
            ("E", (x + 1, y), cell.E),
            ("W", (x - 1, y), cell.W)
        ]
        for direction, (nx, ny), is_wall in directions:
            if not is_wall and (nx, ny) not in visited:
                visited.append((nx, ny))
                parent[(nx, ny)] = ((x, y), direction)
                queue.append((nx, ny))
    current = end
    path: list[str] = []
    if current not in parent.keys():
        return path
    while current != start:
        prev = parent[current][0]
        path.append(parent[current][1])
        current = prev
    path.reverse()
    print(path)
    return path


def imperfect_maze(maze: Maze,
                   protected_cells: list[tuple[int, int]]
                   ) -> tuple[Maze, list[str]]:

    from .maze_utils import remove_wall
    y = 1
    while y < (maze.height - 1):
        x = 1
        while x < (maze.width - 1):
            cell = maze.grid[y][x]
            if not check_protected_cell(cell, protected_cells):
                closed = check_closed_sides(cell)
                if len(closed) > 2:
                    for wall in closed:
                        if random.random() < 0.3:
                            direction, nx, ny = wall
                            next_cell = maze.grid[y+ny][x+nx]
                            if not check_protected_cell(next_cell,
                                                        protected_cells):
                                if len(check_closed_sides(next_cell)) > 1:
                                    remove_wall(cell, next_cell, direction)
            x += 1
        y += 1
    path = recalculate_path(maze)
    return maze, path
