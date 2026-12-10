r"""
Problem: Search a 2D Matrix
Topic: binary-search
Difficulty: medium
Link: https://leetcode.com/problems/search-a-2d-matrix/
Date: 2026-12-10
Hints used: yes 
Time: O(log(rows * cols))
Space: O(1)

Approach
--------
Because each row starts after the previous row ends, reading the matrix row by
row gives one long sorted list. I run a normal binary search over the indices
0 .. rows*cols - 1 without building that list. For a middle index, divmod(mid,
cols) gives the row and column, so I can read the value and compare it with
the target.

Notes
-----
Pattern: binary search on a virtual array (map a 1D index to 2D positions).
Same template as Binary Search: low <= high, mid + 1 and mid - 1.
Check for an empty matrix first, or cols = len(matrix[0]) crashes.
"""


def search_matrix(matrix, target):
    if not matrix or not matrix[0]:
        return False

    rows, cols = len(matrix), len(matrix[0])
    low, high = 0, rows * cols - 1

    while low <= high:
        mid = low + (high - low) // 2
        r, c = divmod(mid, cols)
        value = matrix[r][c]
        if value == target:
            return True
        if value < target:
            low = mid + 1
        else:
            high = mid - 1

    return False


M = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]


def test_examples():
    assert search_matrix(M, 3) is True
    assert search_matrix(M, 13) is False


def test_single_row():
    assert search_matrix([[1, 3, 5, 7]], 5) is True
    assert search_matrix([[1, 3, 5, 7]], 4) is False


def test_single_column():
    assert search_matrix([[1], [3], [5]], 3) is True
    assert search_matrix([[1], [3], [5]], 4) is False


def test_one_by_one():
    assert search_matrix([[5]], 5) is True
    assert search_matrix([[5]], 2) is False


def test_first_and_last_elements():
    assert search_matrix(M, 1) is True
    assert search_matrix(M, 60) is True


def test_target_outside_range():
    assert search_matrix(M, 0) is False
    assert search_matrix(M, 100) is False


def test_empty_matrix():
    assert search_matrix([], 1) is False
    assert search_matrix([[]], 1) is False