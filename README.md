*This project has been created as part of the 42 curriculum by mapszczo and ytumukun*

*This is a documentation for the mazegen package.*

## Introduction

The mazegen module provides an interface for generating mazes with customizable parameters, supporting both perfect and imperfect maze structures.

## Instantiation and Basic Usage

No instantiation required—call the static generate() method directly:


from maze_generator import MazeGenerator

## Features

* Random maze generation
* Perfect maze support
* Configurable maze size
* Custom entry and exit points
* Seed support for reproducible mazes
* ASCII graphical display
* Shortest path calculation
* Export to hexadecimal file format


# Generate a basic perfect maze
maze, solution = MazeGenerator.generate(
    width=21,
    height=21,
    start=(1, 1),
    end=(19, 19),
    is_perfect=True,
    seed=None
)

## Custom Parameters
The generator accepts six parameters for full customization:
Dimensions: width and height (int) define maze size in cells. Both should be greater than 0

Endpoints: start and end as tuple[int, int] specify entry and exit coordinates as (x, y).

Mode: is_perfect (bool) controls maze type—True creates a perfect maze with exactly one solution path; False generates an imperfect maze with loops and multiple paths. 

Reproducibility: optional seed (int | None) initializes the random number generator. Using the same seed produces identical mazes across runs; None uses system entropy for unique results each time.

## Accessing Generated Structures

The method returns a tuple: (Maze class object, solution path list)

# Maze Structure Access:

# Access maze properties
maze, path = MazeGenerator.generate(21, 21, (1, 1), (19, 19), True, seed=42)

print(f"Dimensions: {maze.width}x{maze.height}")
print(f"Start: {maze.start}, End: {maze.end}")
print(f"Perfect maze: {maze.is_perfect}")
print(f"Seed: {maze.seed}")

# Access the grid of MazeCell objects
grid = maze.grid

# Access individual cells
cell = grid[5][5]  # Cell at position (5, 5)
print(f"Cell position: ({cell.x}, {cell.y})")
print(f"North wall: {cell.N}")
print(f"East wall: {cell.E}")
print(f"South wall: {cell.S}")
print(f"West wall: {cell.W}")

## Solution Path Structure

The path variable is a list[str] where each element is a single-character string representing a movement direction:

# Example path structure:
# ['E', 'E', 'E', 'S', 'S', 'E', 'N', 'E', 'E', 'S', ...]

-'N': Move North (decrease y)
-'E': Move East (increase x)
-'S': Move South (increase y)
-'W': Move West (decrease x)

### Tools Used

 -Python 3
 -Git & GitHub
 -VS Code
-Flake8
-MyPy
 -Pytest