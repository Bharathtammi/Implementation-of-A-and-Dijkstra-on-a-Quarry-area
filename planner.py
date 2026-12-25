"""Reproducible A*/Dijkstra benchmark on a four-connected occupancy grid."""
from __future__ import annotations

import argparse
import heapq
import json
import math
from time import perf_counter
from pathlib import Path

SAMPLE = (
    "..........",
    ".####.....",
    "....#.....",
    "....#.....",
    "....#.....",
    "..........",
)


def plan(grid, start, goal, algorithm="astar"):
    if algorithm not in ("astar", "dijkstra"):
        raise ValueError("algorithm must be astar or dijkstra")
    if not grid or not grid[0] or any(len(row) != len(grid[0]) for row in grid):
        raise ValueError("grid must be nonempty and rectangular")
    rows, cols = len(grid), len(grid[0])
    def free(p):
        return 0 <= p[0] < rows and 0 <= p[1] < cols and not grid[p[0]][p[1]]
    if not free(start) or not free(goal):
        raise ValueError("start and goal must be free cells inside the map")
    def h(p):
        return abs(goal[0]-p[0]) + abs(goal[1]-p[1]) if algorithm == "astar" else 0
    frontier = [(h(start), 0, start)]
    costs = {start: 0}
    parents = {}
    expanded = 0
    while frontier:
        _, neg_g, p = heapq.heappop(frontier)
        g = -neg_g
        if g != costs[p]:
            continue
        expanded += 1
        if p == goal:
            path = [goal]
            while path[-1] != start:
                path.append(parents[path[-1]])
            return list(reversed(path)), g, expanded
        for dr, dc in ((-1,0),(0,-1),(1,0),(0,1)):
            q = (p[0]+dr, p[1]+dc)
            if free(q) and g+1 < costs.get(q, math.inf):
                costs[q] = g+1
                parents[q] = p
                heapq.heappush(frontier, (g+1+h(q), -(g+1), q))
    return None, None, expanded


def benchmark(grid, start, goal):
    output = {}
    for method in ("astar", "dijkstra"):
        t = perf_counter()
        path, cost, expanded = plan(grid, start, goal, method)
        output[method] = {"path": path, "cost": cost, "expanded": expanded,
                          "runtime_ms": round((perf_counter()-t)*1000, 3)}
    return output


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--map", type=Path, help="grayscale PGM file (optional)")
    parser.add_argument("--threshold", type=int, default=125, help="free pixel threshold")
    parser.add_argument("--start", type=int, nargs=2, default=(0,0), metavar=("ROW","COL"))
    parser.add_argument("--goal", type=int, nargs=2, metavar=("ROW","COL"))
    args = parser.parse_args(argv)
    if not 0 <= args.threshold <= 255:
        parser.error("threshold must be 0–255")
    if args.map:
        from PIL import Image
        with Image.open(args.map) as image:
            im = image.convert("L")
            grid = [[im.getpixel((col,row)) < args.threshold
                     for col in range(im.width)] for row in range(im.height)]
    else:
        grid = [[c == "#" for c in row] for row in SAMPLE]
    start = tuple(args.start)
    goal = tuple(args.goal) if args.goal else (len(grid)-1,len(grid[0])-1)
    try:
        results = benchmark(grid, start, goal)
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps({"map": str(args.map) if args.map else "synthetic demo",
                      "shape": [len(grid),len(grid[0])], "results": results}, indent=2))
    return 0 if results["astar"]["path"] is not None else 1


if __name__ == "__main__":
    raise SystemExit(main())
