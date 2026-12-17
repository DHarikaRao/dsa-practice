r"""
Problem: Max Area of Island
Topic: graphs
Difficulty: medium
Link: https://leetcode.com/problems/max-area-of-island/
Date: 2026-12-17
Hints used: no
Time: O(rows * cols)
Space: O(rows * cols)

Approach
--------
I flood-fill each unvisited island, count the cells I pop, and keep the largest
count.

Notes
-----
Pattern: same flood fill as Number of Islands, but it measures size.
Only up, down, left and right connect, not diagonals.
"""


def max_area_of_island(grid):
    rows, cols = len(grid), len(grid[0])
    seen = set()
    best = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != 1 or (r, c) in seen:
                continue
            seen.add((r, c))
            stack = [(r, c)]
            area = 0
            while stack:
                x, y = stack.pop()
                area += 1
                for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                    if (0 <= nx < rows and 0 <= ny < cols
                            and grid[nx][ny] == 1 and (nx, ny) not in seen):
                        seen.add((nx, ny))
                        stack.append((nx, ny))
            best = max(best, area)
    return best


def test_example():
    assert max_area_of_island([[0, 1, 0], [1, 1, 0], [0, 0, 1]]) == 3


def test_no_land():
    assert max_area_of_island([[0, 0, 0]]) == 0


def test_whole_grid():
    assert max_area_of_island([[1, 1], [1, 1]]) == 4


def test_diagonals_do_not_connect():
    assert max_area_of_island([[1, 0], [0, 1]]) == 1


def test_largest_is_found_last():
    assert max_area_of_island([[1, 0, 1, 1]]) == 2