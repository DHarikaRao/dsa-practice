r"""
Problem: Pacific Atlantic Water Flow
Topic: graphs
Difficulty: medium
Link: https://leetcode.com/problems/pacific-atlantic-water-flow/
Date: 2026-12-19
Hints used: yes 
Time: O(rows * cols)
Space: O(rows * cols)

Approach
--------
Simulating water from every cell is too slow, so I go backwards. I start from
each ocean's border cells and move to neighbours that are at least as high,
which is the reverse of the flow. This gives every cell that can reach the
Pacific and every cell that can reach the Atlantic. The answer is the cells in
both sets.

Notes
-----
Pattern: multi-source search from the borders, with the flow reversed.
Each cell is visited at most once per ocean, so the time is O(rows * cols).
An explicit stack avoids Python's recursion limit on a 200 x 200 grid.
I sort the result so the tests do not depend on visit order.
"""


def pacific_atlantic(heights):
    rows, cols = len(heights), len(heights[0])

    def reach(starts):
        seen = set(starts)
        stack = list(starts)
        while stack:
            x, y = stack.pop()
            for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if (0 <= nx < rows and 0 <= ny < cols
                        and (nx, ny) not in seen
                        and heights[nx][ny] >= heights[x][y]):
                    seen.add((nx, ny))
                    stack.append((nx, ny))
        return seen

    pacific = [(0, c) for c in range(cols)] + [(r, 0) for r in range(1, rows)]
    atlantic = ([(rows - 1, c) for c in range(cols)]
                + [(r, cols - 1) for r in range(rows - 1)])
    both = reach(pacific) & reach(atlantic)
    return sorted([r, c] for r, c in both)


def test_example():
    heights = [[1, 2, 2, 3, 5], [3, 2, 3, 4, 4], [2, 4, 5, 3, 1],
               [6, 7, 1, 4, 5], [5, 1, 1, 2, 4]]
    assert pacific_atlantic(heights) == [[0, 4], [1, 3], [1, 4], [2, 2],
                                         [3, 0], [3, 1], [4, 0]]


def test_single_cell():
    assert pacific_atlantic([[7]]) == [[0, 0]]


def test_flat_grid():
    assert pacific_atlantic([[1, 1], [1, 1]]) == [[0, 0], [0, 1], [1, 0], [1, 1]]


def test_single_row():
    assert pacific_atlantic([[1, 2, 3]]) == [[0, 0], [0, 1], [0, 2]]


def test_single_column():
    assert pacific_atlantic([[3], [2], [1]]) == [[0, 0], [1, 0], [2, 0]]