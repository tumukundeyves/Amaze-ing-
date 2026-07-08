class MazeCell:
    def __init__(self, x: int, y: int, N: bool = True,
                 E: bool = True, S: bool = True,
                 W: bool = True, visited: bool = False) -> None:
        self.x = x
        self.y = y
        self.N = N
        self.E = E
        self.S = S
        self.W = W
        self.visited = visited

    def visit(self) -> None:
        self.visited = True

    def reset(self) -> None:
        self.visited = False


class Maze:
    def __init__(self, grid: list[list[MazeCell]],
                 width: int, height: int, start: tuple[int, int],
                 end: tuple[int, int], is_perfect: bool,
                 seed: int | None = None) -> None:
        self.grid = grid
        self.width = width
        self.height = height
        self.start = start
        self.end = end
        self.is_perfect = is_perfect
        self.seed = seed
        self.pattern_error = ""
