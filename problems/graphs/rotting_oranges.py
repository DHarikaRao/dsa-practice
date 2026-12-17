r"""
Problem: Rotting Oranges
Topic: graphs
Difficulty: medium
Link: https://leetcode.com/problems/rotting-oranges/
Date: 2026-12-17
Hints used: yes 
Time: O(rows * cols)
Space: O(rows * cols)

Approach
--------
I put every rotten orange in a queue at the start and count the fresh ones. Each
BFS level is one minute. If fresh oranges remain at the end, I return -1.

Notes
-----
Pattern: multi-source BFS.
The loop stops when no fresh orange is left, so no extra minute is counted.
"""
from collections import deque


def oranges_rotting(grid):
    g = [row[:] for row in grid]
    rows, cols = len(g), len(g[0])
    queue = deque()
    fresh = 0
    for r in range(rows):
        for c in range(cols):
            if g[r][c] == 2:
                queue.append((r, c))
            elif g[r][c] == 1:
                fresh += 1

    minutes = 0
    while queue and fresh:
        minutes += 1
        for _ in range(len(queue)):
            x, y = queue.popleft()
            for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if 0 <= nx < rows and 0 <= ny < cols and g[nx][ny] == 1:
                    g[nx][ny] = 2
                    fresh -= 1
                    queue.append((nx, ny))
    return -1 if fresh else minutes


def test_example():
    assert oranges_rotting([[2, 1, 1], [1, 1, 0], [0, 1, 1]]) == 4


def test_unreachable():
    assert oranges_rotting([[2, 1, 1], [0, 1, 1], [1, 0, 1]]) == -1


def test_no_fresh():
    assert oranges_rotting([[0, 2]]) == 0


def test_no_rotten():
    assert oranges_rotting([[1]]) == -1


def test_multiple_sources():
    assert oranges_rotting([[2, 1, 1, 1, 2]]) == 2