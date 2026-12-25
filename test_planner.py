import unittest
from planner import plan, benchmark


class PlannerTests(unittest.TestCase):
    def test_optimal_path_avoids_obstacles(self):
        grid = [[0,1,0],[0,1,0],[0,0,0]]
        for algo in ("astar", "dijkstra"):
            path, cost, expanded = plan(grid, (0,0), (0,2), algo)
            self.assertEqual(cost, 6)
            self.assertEqual(len(path), 7)
            self.assertTrue(all(not grid[r][c] for r,c in path))
            self.assertTrue(all(abs(r1-r2)+abs(c1-c2)==1 for (r1,c1),(r2,c2) in zip(path,path[1:])))
            self.assertGreater(expanded, 0)

    def test_unreachable_goal(self):
        for algo in ("astar", "dijkstra"):
            self.assertEqual(plan([[0,1,0]],(0,0),(0,2),algo)[:2], (None,None))

    def test_start_equals_goal(self):
        self.assertEqual(plan([[0]], (0,0),(0,0))[:2], ([(0,0)],0))

    def test_invalid_inputs(self):
        for grid, start, goal in [([], (0,0), (0,0)), ([[0,1]],(0,0),(0,1)), ([[0]],(-1,0),(0,0))]:
            with self.assertRaises(ValueError):
                plan(grid,start,goal)

    def test_benchmark_same_optimum(self):
        report = benchmark([[0]*8 for _ in range(6)], (0,0),(5,7))
        self.assertEqual(report["astar"]["cost"], report["dijkstra"]["cost"])


if __name__ == "__main__":
    unittest.main()
