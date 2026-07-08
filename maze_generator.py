from .maze import Maze
from .perfect_maze import maze_grid, depth_first
from .maze_utils import char_pattern_to_coordinates
from .maze_utils import make_pattern
from .imperfect import imperfect_maze
from .output_creator import create_file
import random


class MazeGenerator:
    @staticmethod
    def generate(width: int, height: int, start: tuple[int, int],
                 end: tuple[int, int], is_perfect: bool,
                 seed: int | None = None) -> tuple[Maze, list[str]]:
        random.seed(seed)
        maze = maze_grid(width, height, start, end, is_perfect)
        maze.seed = seed
        mid_x = int(maze.width/2)
        mid_y = int(maze.height/2)
        pattern = [
            "#*#*###",
            "#*#***#",
            "###*###",
            "**#*#**",
            "**#*###"
        ]

        pattern_42 = char_pattern_to_coordinates(pattern, mid_x, mid_y)
        make_pattern(maze, pattern_42)
        maze, path = depth_first(maze)
        create_file(maze, path, "output")
        if not is_perfect:
            maze, path = imperfect_maze(maze, pattern_42)
        return maze, path
