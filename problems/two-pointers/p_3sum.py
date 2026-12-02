r"""
Problem: 3Sum
Topic: two-pointers
Difficulty: medium
Link: https://leetcode.com/problems/3sum/
Date: 2026-12-02
Hints used: no
Time: O(n^2)
Space: O(1) extra (ignoring the output and the sort)

Approach
--------
Sort the array, then fix one number at index i and solve Two Sum II on the
rest: put left at i + 1 and right at the end, and move them based on whether
the three-number sum is below, above, or equal to zero. Skip repeated values
for i, left and right so no triplet is produced twice. Each fixed i costs one
O(n) sweep, so the total is O(n^2).

Notes
-----
- Pattern: sort + fix one element + opposite-ends two pointers (Two Sum II
  inside a loop).
- Gotcha: skip duplicates for i with `nums[i] == nums[i - 1]`, and skip
  duplicates for left/right only AFTER recording a triplet.
- Early exit: if nums[i] > 0, no triplet is possible (everything after is
  bigger), so break.
- Generator names the function p_3sum because names can't start with a digit.
"""


def p_3sum(nums: list[int]) -> list[list[int]]:
    nums = sorted(nums)
    result = []
    n = len(nums)

    for i in range(n - 2):
        if nums[i] > 0:
            break
        if i > 0 and nums[i] == nums[i - 1]:
            continue

        left, right = i + 1, n - 1
        while left < right:
            total = nums[i] + nums[left] + nums[right]
            if total < 0:
                left += 1
            elif total > 0:
                right -= 1
            else:
                result.append([nums[i], nums[left], nums[right]])
                left += 1
                right -= 1
                while left < right and nums[left] == nums[left - 1]:
                    left += 1
                while left < right and nums[right] == nums[right + 1]:
                    right -= 1

    return result


def normalize(triplets):
    return sorted(sorted(t) for t in triplets)


def test_examples():
    assert normalize(p_3sum([-1, 0, 1, 2, -1, -4])) == [[-1, -1, 2], [-1, 0, 1]]
    assert normalize(p_3sum([0, 0, 0, 0])) == [[0, 0, 0]]


def test_edge_cases():
    assert p_3sum([1, 2, 3]) == []                                   # no valid triplet
    assert p_3sum([0, 0, 0]) == [[0, 0, 0]]                          # all zeros
    assert normalize(p_3sum([-2, 0, 0, 2, 2])) == [[-2, 0, 2]]       # repeated values
    assert normalize(p_3sum([-1, -1, -1, 2, 2])) == [[-1, -1, 2]]    # many repeats
    assert p_3sum([-5, -4, -3]) == []                                # all negative
