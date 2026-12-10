r"""
Problem: Search in Rotated Sorted Array
Topic: binary-search
Difficulty: medium
Link: https://leetcode.com/problems/search-in-rotated-sorted-array/
Date: 2026-12-10
Hints used: yes 
Time: O(log n)
Space: O(1)

Approach
--------
After a rotation, at least one half around the middle is always sorted. At each
step I find which half is sorted by comparing nums[low] with nums[mid]. If the
target lies inside the sorted half's range, I search that half. Otherwise I
search the other half. This halves the range every time, so it stays O(log n).

Notes
-----
Pattern: binary search on a rotated array (decide which side is sorted, then
check whether the target is in that sorted side).
Use `nums[low] <= nums[mid]` with <=, so a range with one or two elements is
treated as "left side sorted". Use a strict < on the end that is mid, because
nums[mid] was already checked and is not the target.
Alternative: find the pivot first (Find Minimum in Rotated Sorted Array), then
run a normal binary search on the correct part.
"""


def search_rotated(nums, target):
    low, high = 0, len(nums) - 1

    while low <= high:
        mid = low + (high - low) // 2
        if nums[mid] == target:
            return mid

        if nums[low] <= nums[mid]:  # left half is sorted
            if nums[low] <= target < nums[mid]:
                high = mid - 1
            else:
                low = mid + 1
        else:  # right half is sorted
            if nums[mid] < target <= nums[high]:
                low = mid + 1
            else:
                high = mid - 1

    return -1


def test_examples():
    assert search_rotated([4, 5, 6, 7, 0, 1, 2], 0) == 4
    assert search_rotated([4, 5, 6, 7, 0, 1, 2], 3) == -1


def test_not_rotated():
    assert search_rotated([1, 3, 5, 7, 9], 7) == 3
    assert search_rotated([1, 3, 5, 7, 9], 1) == 0
    assert search_rotated([1, 3, 5, 7, 9], 4) == -1


def test_one_element():
    assert search_rotated([1], 1) == 0
    assert search_rotated([1], 0) == -1


def test_two_elements():
    assert search_rotated([3, 1], 1) == 1
    assert search_rotated([3, 1], 3) == 0
    assert search_rotated([1, 3], 3) == 1
    assert search_rotated([1, 3], 0) == -1


def test_pivot_edges():
    nums = [4, 5, 6, 7, 0, 1, 2]
    assert search_rotated(nums, 4) == 0
    assert search_rotated(nums, 7) == 3
    assert search_rotated(nums, 2) == 6


def test_empty_list():
    assert search_rotated([], 5) == -1


def test_every_rotation_and_target():
    base = [1, 3, 5, 7, 9, 11, 13]
    for k in range(len(base)):
        nums = base[k:] + base[:k]
        for t in range(0, 15):
            expected = nums.index(t) if t in nums else -1
            assert search_rotated(nums, t) == expected