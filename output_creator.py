from .maze import Maze, MazeCell


def cell_to_bin(cell: MazeCell) -> int:
    return (cell.N << 0) | (cell.E << 1) | (cell.S << 2) | (cell.W << 3)


def create_file(maze: Maze, path: list[str], filename: str) -> None:
    f = open(f"{filename}.txt", "w")
    j = 0
    i = 0

    while j < maze.height:
        i = 0
        while i < maze.width:
            number = cell_to_bin(maze.grid[j][i])
            f.write(format(number, 'X'))
            i += 1
        f.write("\n")
        j += 1
    f.write("\n")
    f.write(f"{maze.start[0]},{maze.start[1]}\n")
    f.write(f"{maze.end[0]},{maze.end[1]}\n")
    for d in path:
        f.write(d)
    f.write("\n")
