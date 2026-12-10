r"""
Problem: Koko Eating Bananas
Topic: binary-search
Difficulty: medium
Link: https://leetcode.com/problems/koko-eating-bananas/
Date: 2026-12-10
Hints used: yes 
Time: O(n log max(piles))
Space: O(1)

Approach
--------
If Koko can finish at speed k, she can also finish at any faster speed, so the
speeds are split into "too slow" and "fast enough". That lets me binary search
the speed between 1 and the largest pile. For a middle speed I count the hours
as the sum of ceil(pile / speed) over all piles. If that is within h hours the
speed works, so I keep it and look for a smaller one. Otherwise I need a faster
speed.

Notes
-----
Pattern: binary search on the answer (search the possible values, not an
array). The loop is `low < high` and `high = mid` when the speed works, because
mid itself may be the answer. Ceiling division without floats is
(pile + speed - 1) // speed. The upper bound max(piles) always works because
len(piles) <= h.
"""


def min_eating_speed(piles, h):
    low, high = 1, max(piles)

    while low < high:
        mid = (low + high) // 2
        hours = sum((pile + mid - 1) // mid for pile in piles)
        if hours <= h:
            high = mid
        else:
            low = mid + 1

    return low


def test_examples():
    assert min_eating_speed([3, 6, 7, 11], 8) == 4
    assert min_eating_speed([30, 11, 23, 4, 20], 5) == 30
    assert min_eating_speed([30, 11, 23, 4, 20], 6) == 23


def test_h_equals_number_of_piles():
    assert min_eating_speed([3, 6, 7, 11], 4) == 11
    assert min_eating_speed([1, 1, 1, 1], 4) == 1


def test_single_pile():
    assert min_eating_speed([10], 1) == 10
    assert min_eating_speed([10], 5) == 2
    assert min_eating_speed([1], 1) == 1


def test_very_large_piles():
    assert min_eating_speed([10**9], 2) == 5 * 10**8
    assert min_eating_speed([10**9, 10**9, 10**9], 3) == 10**9
    assert min_eating_speed([312884470], 312884469) == 2


def test_lots_of_time():
    assert min_eating_speed([5, 9, 3], 100) == 1