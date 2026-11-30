r"""
Problem: Contains Duplicate
Topic: arrays-hashing
Difficulty: easy
Link: https://leetcode.com/problems/contains-duplicate/
Date: 2026-11-30
Hints used: no
Time: O(n)
Space: O(n)

Approach
--------
I go through the list once and keep a set of the numbers I have already seen.
For each number I check the set first. If it is already there, I return True
right away. If I reach the end without a repeat, I return False.

Notes
-----
The slow way is to compare every pair of numbers, which is O(n^2). A set lets
me check "have I seen this?" in O(1), so one pass is enough. I check before
adding so the loop can stop at the first repeat.
I forgot to add nums as a parameter at first, so the function failed. I fixed
that and replaced the template test with real examples.
Trade-off: sorting and comparing neighbours uses less extra memory, but it
takes O(n log n) time. The set uses O(n) memory to get O(n) time.
Pattern to remember: "have I seen this before?" usually means a set or dict.
"""


def contains_duplicate(nums):
    seen = set()
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    return False


def test_examples():
    assert contains_duplicate([1, 2, 3, 1]) is True
    assert contains_duplicate([1, 2, 3, 4]) is False


def test_edge_cases():
    assert contains_duplicate([5]) is False          # one element
    assert contains_duplicate([7, 7, 7, 7]) is True  # all elements equal
