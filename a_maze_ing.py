from mazegen import interactive_maze
from mazegen import MazeGenerator, parse_config
import sys


def main() -> None:
    if len(sys.argv) < 2:
        print("No config file provided.")
    else:
        file = sys.argv[1]
        variables = parse_config(file)
        maze, path = MazeGenerator.generate(variables["WIDTH"],
                                            variables["HEIGHT"],
                                            variables["ENTRY"],
                                            variables["EXIT"],
                                            variables["PERFECT"],
                                            variables["SEED"])
        interactive_maze(maze, path)


if __name__ == "__main__":
    main()
