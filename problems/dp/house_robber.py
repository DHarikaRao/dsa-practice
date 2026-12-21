r"""
Problem: House Robber
Topic: dp
Difficulty: medium
Link: https://leetcode.com/problems/house-robber/
Date: 2026-12-21
Hints used: no
Time: O(n)
Space: O(1)

Approach
--------
At each house I choose: skip it and keep the best total so far, or rob it and add
it to the best total from two houses back. I keep only those two totals.

Notes
-----
Pattern: 1D dynamic programming with two rolling values.
best[i] = max(best[i - 1], best[i - 2] + nums[i]).
"""


def rob(nums):
    skip, take = 0, 0  # best total up to two houses back, and up to the previous house
    for money in nums:
        skip, take = take, max(take, skip + money)
    return take


def test_examples():
    assert rob([1, 2, 3, 1]) == 4
    assert rob([2, 7, 9, 3, 1]) == 12


def test_one_house():
    assert rob([5]) == 5


def test_two_houses():
    assert rob([2, 9]) == 9


def test_all_zero():
    assert rob([0, 0, 0]) == 0


def test_skip_two_in_a_row():
    assert rob([2, 1, 1, 2]) == 4