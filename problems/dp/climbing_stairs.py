r"""
Problem: Climbing Stairs
Topic: dp
Difficulty: easy
Link: https://leetcode.com/problems/climbing-stairs/
Date: 2026-12-21
Hints used: no
Time: O(n)
Space: O(1)

Approach
--------
To stand on step n, I came from step n - 1 or step n - 2, so
ways(n) = ways(n - 1) + ways(n - 2). I only need the last two values, so I keep
two variables and move them forward one step at a time.

Notes
-----
Pattern: 1D dynamic programming (the Fibonacci recurrence).
Plain recursion without memoisation is exponential, so I iterate.
Base cases: ways(1) = 1 and ways(2) = 2.
"""


def climb_stairs(n):
    prev, cur = 1, 1  # ways(0) = 1, ways(1) = 1
    for _ in range(n - 1):
        prev, cur = cur, prev + cur
    return cur


def test_examples():
    assert climb_stairs(2) == 2
    assert climb_stairs(3) == 3
    assert climb_stairs(5) == 8


def test_one_step():
    assert climb_stairs(1) == 1


def test_two_steps():
    assert climb_stairs(2) == 2


def test_largest_n():
    assert climb_stairs(45) == 1836311903


def test_small_values():
    assert [climb_stairs(i) for i in range(1, 8)] == [1, 2, 3, 5, 8, 13, 21]