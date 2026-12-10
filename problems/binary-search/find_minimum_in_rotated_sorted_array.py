r"""
Problem: Find Minimum in Rotated Sorted Array
Topic: binary-search
Difficulty: medium
Link: https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/
Date: 2026-12-10
Hints used: yes 
Time: O(log n)
Space: O(1)

Approach
--------
The minimum is the point where the sorted order wraps around. I compare the
middle element with the rightmost one. If the middle is bigger than the right
end, the wrap point (and the minimum) must be to the right of mid, so I move
low to mid + 1. Otherwise the right part is sorted, so the minimum is at mid or
to its left, and I move high to mid. When low and high meet, that index holds
the minimum.

Notes
-----
Pattern: binary search for a boundary using `low < high` and `high = mid`.
Compare with nums[high], not nums[low]: comparing with nums[low] is ambiguous
for an array that is not rotated at all.
This is the pivot idea used in Search in Rotated Sorted Array.
"""


def find_min(nums):
    low, high = 0, len(nums) - 1

    while low < high:
        mid = (low + high) // 2
        if nums[mid] > nums[high]:
            low = mid + 1
        else:
            high = mid

    return nums[low]


def test_examples():
    assert find_min([3, 4, 5, 1, 2]) == 1
    assert find_min([4, 5, 6, 7, 0, 1, 2]) == 0
    assert find_min([11, 13, 15, 17]) == 11


def test_not_rotated():
    assert find_min([1, 2, 3, 4, 5]) == 1
    assert find_min([-5, -2, 0, 9]) == -5


def test_one_element():
    assert find_min([7]) == 7


def test_rotated_by_one_position():
    assert find_min([5, 1, 2, 3, 4]) == 1
    assert find_min([2, 3, 4, 5, 1]) == 1


def test_two_elements():
    assert find_min([2, 1]) == 1
    assert find_min([1, 2]) == 1


def test_every_rotation():
    base = [-4, -1, 0, 3, 8, 12, 20]
    for k in range(len(base)):
        assert find_min(base[k:] + base[:k]) == -4