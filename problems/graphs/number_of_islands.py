r"""
Problem: Number of Islands
Topic: graphs
Difficulty: medium
Link: https://leetcode.com/problems/number-of-islands/
Date: 2026-12-17
Hints used: no
Time: O(rows * cols)
Space: O(rows * cols)

Approach
--------
I scan every cell. Each time I find unvisited land, I count one island and
flood-fill it with an explicit stack, so none of its cells is counted again.

Notes
-----
Pattern: grid DFS (flood fill).
I mark a cell when I push it, so it is never pushed twice.
An explicit stack avoids Python's recursion limit on large grids.
I work on a copy so the caller's grid is not changed.
"""


def num_islands(grid):
    g = [list(row) for row in grid]
    rows, cols = len(g), len(g[0])
    count = 0
    for r in range(rows):
        for c in range(cols):
            if g[r][c] != "1":
                continue
            count += 1
            g[r][c] = "0"
            stack = [(r, c)]
            while stack:
                x, y = stack.pop()
                for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                    if 0 <= nx < rows and 0 <= ny < cols and g[nx][ny] == "1":
                        g[nx][ny] = "0"
                        stack.append((nx, ny))
    return count


def test_one_island():
    assert num_islands(["11110", "11010", "11000", "00000"]) == 1


def test_three_islands():
    assert num_islands(["11000", "11000", "00100", "00011"]) == 3


def test_all_water():
    assert num_islands(["000", "000"]) == 0


def test_single_cell():
    assert num_islands(["1"]) == 1


def test_large_all_land():
    assert num_islands(["1" * 300] * 300) == 1