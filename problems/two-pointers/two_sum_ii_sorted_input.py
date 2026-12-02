r"""
Problem: Two Sum II (sorted input)
Topic: two-pointers
Difficulty: medium
Link: https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/
Date: 2026-12-02
Hints used: no
Time: O(n)
Space: O(1)

Approach
--------
Because the array is sorted, put one pointer at the start and one at the end
and look at their sum. If the sum is too small, move the left pointer right to
get a bigger value; if it is too big, move the right pointer left to get a
smaller one. Each step discards one element that can never be part of the
answer, so one pass finds the pair in O(n) time with no extra memory.

Notes
-----
- Pattern: opposite-ends two pointers on a SORTED array. Sorted order is what
  makes the move decision safe. On an unsorted array, use a hash map instead.
- Gotcha: the answer is 1-indexed, so return [left + 1, right + 1].
- Gotcha: the same element can't be used twice, which is why the loop is
  left < right (not <=). Duplicates like [3, 3] are fine.
- Compare with Two Sum (unsorted): hash map O(n) time / O(n) space. Here the
  sorted guarantee buys O(1) space.
- Same family as Valid Palindrome (pointers from both ends, move inward).
"""


def two_sum_ii_sorted_input(numbers: list[int], target: int) -> list[int]:
    left, right = 0, len(numbers) - 1

    while left < right:
        total = numbers[left] + numbers[right]
        if total == target:
            return [left + 1, right + 1]      # 1-indexed
        if total < target:
            left += 1                         # need a bigger sum
        else:
            right -= 1                        # need a smaller sum

    return []                                 # problem guarantees a solution


def test_examples():
    # pytest runs every function named test_*.
    assert two_sum_ii_sorted_input([2, 7, 11, 15], 9) == [1, 2]
    assert two_sum_ii_sorted_input([2, 3, 4], 6) == [1, 3]
    assert two_sum_ii_sorted_input([-1, 0], -1) == [1, 2]


def test_edge_cases():
    assert two_sum_ii_sorted_input([3, 3], 6) == [1, 2]                      # duplicates
    assert two_sum_ii_sorted_input([1, 2, 3, 4, 4, 9, 56, 90], 8) == [4, 5]  # pair of equal values
    assert two_sum_ii_sorted_input([-3, -1, 0, 2, 4], 1) == [1, 5]           # negatives
    assert two_sum_ii_sorted_input([1, 2, 3, 4, 5], 9) == [4, 5]             # answer at the far end
    assert two_sum_ii_sorted_input([5, 25, 75], 100) == [2, 3]               # answer at the end