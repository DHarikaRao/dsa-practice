r"""
Problem: Binary Search
Topic: binary-search
Difficulty: easy
Link: https://leetcode.com/problems/binary-search/
Date: 2026-12-10
Hints used: yes 
Time: O(log n)
Space: O(1)

Approach
--------
The array is sorted, so I compare the target with the middle element and throw
away the half that cannot contain it. I keep two pointers, low and high, around
the part that is still possible. If the middle value is too small I move low
past it, if it is too big I move high before it, and when low passes high the
target is not in the array.

Notes
-----
Pattern: binary search on a sorted array (the basis for rotated arrays and
"binary search on the answer" problems later).
Use 'low <= high' so a single remaining element still gets checked, and move
the pointers to mid + 1 and mid - 1, not to mid, or the loop can run forever.
"""


def binary_search(nums, target):
    low, high = 0, len(nums) - 1

    while low <= high:
        mid = low + (high - low) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1


def test_examples():
    assert binary_search([-1, 0, 3, 5, 9, 12], 9) == 4
    assert binary_search([-1, 0, 3, 5, 9, 12], 2) == -1


def test_one_element():
    assert binary_search([5], 5) == 0
    assert binary_search([5], 3) == -1


def test_target_smaller_than_everything():
    assert binary_search([1, 3, 5, 7], 0) == -1


def test_target_larger_than_everything():
    assert binary_search([1, 3, 5, 7], 10) == -1


def test_first_and_last_positions():
    assert binary_search([1, 3, 5, 7, 9], 1) == 0
    assert binary_search([1, 3, 5, 7, 9], 9) == 4


def test_empty_list():
    assert binary_search([], 4) == -1