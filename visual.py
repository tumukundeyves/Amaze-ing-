from .maze import Maze, MazeCell
from .maze_generator import MazeGenerator


class Colors:
    RESET = "\033[0m"
    START = "\033[1;34m"
    END = "\033[1;34m"
    PATH = "\033[1;35m"
    WALL = "\033[30m"


def is_closed(cell: MazeCell) -> bool:
    return cell.N and cell.S and cell.W and cell.E


def path_to_cells(start: tuple[int, int],
                  path: list[str]) -> list[tuple[int, int]]:
    x, y = start
    cells = [(x, y)]

    for direction in path:
        if direction == "N":
            y -= 1
        elif direction == "S":
            y += 1
        elif direction == "E":
            x += 1
        elif direction == "W":
            x -= 1
        cells.append((x, y))
    return cells


def print_maze(maze: Maze, path_cells: list[tuple[int, int]],
               show_path: bool) -> None:
    width = maze.width
    height = maze.height
    grid = maze.grid
    # Top border
    print(Colors.WALL + "+" + "---+" * width + Colors.WALL)
    for y in range(height):
        # Row with vertical walls
        row1 = Colors.WALL + "|" + Colors.RESET
        # Row with horizontal walls
        row2 = Colors.WALL + "+" + Colors.RESET

        for x in range(width):
            cell = grid[y][x]
            # Cell content
            if (x, y) == maze.start:
                row1 += Colors.START + " S " + Colors.RESET
            elif (x, y) == maze.end:
                row1 += Colors.END + " E " + Colors.RESET
            elif (x, y) in path_cells and show_path:
                row1 += Colors.PATH + " * " + Colors.RESET
            elif is_closed(cell):
                row1 += "███"
            else:
                row1 += "   "
            # East wall
            if cell.E:
                row1 += Colors.WALL + "|" + Colors.RESET
            else:
                row1 += " "
            # South wall
            if cell.S:
                row2 += Colors.WALL + "---+" + Colors.RESET
            else:
                row2 += Colors.WALL + "   +" + Colors.RESET

        print(row1)
        print(row2)


def interactive_maze(maze: Maze, path: list[str]) -> None:
    show_path = True
    path_cells = path_to_cells(maze.start, path)

    wall_colors = [
        "\033[0;37m",
        "\033[32m",
        "\033[36m",
        "\033[1;34m",
    ]
    color_index = 0
    while True:
        print("\033[H\033[J", end='')
        Colors.WALL = wall_colors[color_index]
        if maze.pattern_error:
            print(maze.pattern_error)
        print_maze(maze, path_cells, show_path)
        print("[q] quit    [c] change wall color    [p] show/hide path")
        print("[r] regenerate the maze")
        try:
            choice = input("> ").lower()
        except Exception as e:
            print(e)
            continue
        if choice == "q":
            break
        elif choice == "c":
            color_index = (color_index + 1) % len(wall_colors)
        elif choice == "p":
            show_path = not show_path
        elif choice == "r":
            maze, path = MazeGenerator.generate(maze.width, maze.height,
                                                maze.start, maze.end,
                                                maze.is_perfect)
            path_cells = path_to_cells(maze.start, path)
