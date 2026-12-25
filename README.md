# Path Planning on Quarry Maps: A* vs Dijkstra

This project compares **A\*** and **Dijkstra's algorithm** for shortest-path planning on occupancy-grid maps generated from a real quarry area at RELLIS Campus.
Implemented in Python with Google Colab notebooks, the project evaluates how each algorithm behaves as map resolution becomes finer and search space grows larger.

## Highlights

- Compares informed and uninformed graph-search algorithms on the same terrain maps.
- Uses real occupancy-grid data derived from quarry-area PGM images.
- Tests performance across 10x10 m, 5x5 m, and 2x2 m map resolutions.
- Visualizes the planned route directly on the map output.

## Table of Contents

- [Project Goal](#project-goal)
- [Why This Project Matters](#why-this-project-matters)
- [Algorithms Used](#algorithms-used)
- [Map Modeling](#map-modeling)
- [Repository Layout](#repository-layout)
- [How to Run](#how-to-run)
- [Performance Snapshot](#performance-snapshot)
- [Dependencies](#dependencies)
- [Author](#author)

## Project Goal

The main objective is to compute an optimal path between a start position and a goal position on quarry terrain maps represented as occupancy grids.
The project then compares both algorithms using two practical criteria: pathfinding behavior and computation time.

## Why This Project Matters

Path-planning performance changes sharply as resolution increases because the number of searchable cells rises and the algorithm must inspect more of the environment.
This makes the project a useful demonstration of why heuristic-guided search such as A* is often preferred in robotics and autonomous navigation.

## Algorithms Used

### A* Search — `A_star.ipynb`

A* is an informed search algorithm that combines accumulated travel cost with a heuristic estimate of the remaining distance to the goal.
The implementation uses the evaluation function `f(n) = g(n) + h(n)`, where `g(n)` is the cost from the start node and `h(n)` is the Euclidean heuristic.

**Key characteristics**
- 4-directional movement: up, down, left, right.
- Priority-based expansion using `PriorityQueue`.
- Helper routines for coordinate conversion, heuristic calculation, child-node generation, and core search execution.

### Dijkstra's Algorithm — `Djkstra.ipynb`

Dijkstra's algorithm is an uninformed shortest-path method that expands nodes solely according to cumulative travel cost.
Its evaluation function is `f(n) = g(n)`, which means no heuristic is used to guide the search toward the goal.

**Key characteristics**
- 4-directional movement on the occupancy grid.
- Priority-queue-based node expansion.
- Core routines for search, neighbor generation, and node travel-cost computation.

## Map Modeling

The terrain is represented using PGM occupancy-grid images of the quarry area.
Cells are classified through `PerceptionMapper`, where pixels with intensity greater than or equal to 125 are treated as free space with cost `1`, and pixels below 125 are treated as obstacles with cost `1000`.
The resulting path is displayed as an overlay on the Matplotlib-rendered map.

## Repository Layout

```text
.
├── A_star.ipynb        # A* implementation and visualization
├── Djkstra.ipynb       # Dijkstra implementation and visualization
├── index.html          # Supporting HTML file
├── main.cpython-311.pyc
├── .gitignore
└── README.md
```

The repository is organized around two primary notebooks, each dedicated to one algorithm and its path-planning workflow.

## Reproducible command-line benchmark

Run the included synthetic demo without downloading any quarry images:

```bash
python planner.py
python -m unittest -v test_planner
```

To compare on your own grayscale PGM occupancy map:

```bash
python -m pip install -r requirements.txt
python planner.py --map your-map.pgm --start 0 0 --goal 10 10
```

Coordinates are zero-indexed (row, column). Unlike the original notebooks' penalty of 1000 for dark cells, the CLI treats pixels below 125 as **impassable**. Both searches use identical four-neighbor unit costs and return cost, expanded cells, runtime and route; the A* heuristic is Manhattan distance. Results are comparable for a single run, but elapsed time depends on hardware. The synthetic demo is not a replication of the original quarry measurements.

## How to Run the original notebooks

1. Open the project notebooks in Google Colab or Jupyter Notebook.
2. Upload the required PGM quarry-area map files.
3. Run all cells in either `A_star.ipynb` or `Djkstra.ipynb`.
4. Review the generated visualization and the simulation-time output.

During execution, the notebook loads the occupancy grid, runs the selected pathfinding algorithm for start and goal pairs, and plots the computed route over the map.

## Performance Snapshot

| Resolution | Dijkstra | A* |
|---|---|---|
| 10x10 m | ~0.03 s  | Faster through heuristic guidance  |
| 5x5 m | ~0.5 s  | Faster through heuristic guidance  |
| 2x2 m | ~5.8 s  | Faster through heuristic guidance  |

The reported results show that A* outperforms Dijkstra in runtime, especially at finer map resolutions where the search space becomes larger.

## Dependencies

- Python 3.x.
- `numpy`.
- `matplotlib`.
- `queue` from the Python standard library.
- `time` from the Python standard library.
- `PIL` / `Pillow` for image loading.

Install the required external packages with:

```bash
pip install numpy matplotlib Pillow
```

## Author

**Bharathtammi** created the project, which is described on GitHub as a Python implementation developed in Google Colab.
