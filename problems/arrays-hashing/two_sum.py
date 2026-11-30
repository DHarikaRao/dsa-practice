r"""
Problem: Two Sum
Topic: arrays-hashing
Difficulty: easy
Link: https://leetcode.com/problems/two-sum/
Date: 2026-11-30
Hints used: yes
Time: O(n)
Space: O(n)

Approach
--------
Scan the list once and keep a dictionary of value -> index for the numbers seen
so far. For each number x, check whether target - x is already in the dictionary;
if it is, return its index and the current index. Check before storing x, so an
element is never paired with itself.

Notes
-----
Pattern: hash map lookup instead of a second loop (brute force is O(n^2)).
Remember: [3, 3] with target 6 works only because the check happens before the store.
"""


def two_sum(nums, target):
    seen = {}  # value -> index
    for i, x in enumerate(nums):
        need = target - x
        if need in seen:
            return [seen[need], i]
        seen[x] = i


def test_examples():
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]


def test_edge_cases():
    assert two_sum([3, 3], 6) == [0, 1]
    assert two_sum([-1, -2, -3, -4], -6) == [1, 3]
    assert two_sum([1, 2, 3, 9, 14], 23) == [3, 4]