r"""
Problem: Jump Game
Topic: greedy
Difficulty: medium
Link: https://leetcode.com/problems/jump-game/
Date: 2026-12-23
Hints used: no 
Time: O(n)
Space: O(1)

Approach
--------
I do not need the exact path, only how far I can possibly get. I walk through the
array keeping `farthest`, the largest index reachable so far. At each index i, if
i is beyond `farthest`, I can never stand here, so the answer is False. Otherwise
I update farthest with i + nums[i]. If I get through the whole array, the last
index is reachable.

Notes
-----
Pattern: greedy (keep one number, the best reach so far, instead of trying every
path). Trying all jumps recursively is exponential, and a DP table is O(n^2).
A zero is only a problem when farthest cannot get past it.
Check `i > farthest` before using nums[i], or an unreachable index can extend the
reach by mistake.
"""
from functools import lru_cache


def can_jump(nums):
    farthest = 0
    for i, jump in enumerate(nums):
        if i > farthest:
            return False
        farthest = max(farthest, i + jump)
    return True


def brute_force(nums):
    """A slow recursive version, used to check the greedy one."""
    n = len(nums)

    @lru_cache(maxsize=None)
    def f(i):
        if i >= n - 1:
            return True
        return any(f(i + step) for step in range(1, nums[i] + 1))

    return f(0)


def test_examples():
    assert can_jump([2, 3, 1, 1, 4]) is True
    assert can_jump([3, 2, 1, 0, 4]) is False


def test_one_element():
    assert can_jump([0]) is True
    assert can_jump([7]) is True


def test_leading_zero():
    assert can_jump([0, 1]) is False
    assert can_jump([0, 0]) is False
    assert can_jump([0, 2, 3]) is False


def test_zeros_in_the_middle_that_can_be_jumped_over():
    assert can_jump([2, 0, 0]) is True
    assert can_jump([3, 0, 0, 0]) is True
    assert can_jump([2, 5, 0, 0]) is True
    assert can_jump([1, 2, 0, 1]) is True


def test_zero_that_cannot_be_passed():
    assert can_jump([1, 1, 0, 1]) is False
    assert can_jump([2, 0, 1, 0, 1]) is False


def test_zero_at_the_end():
    assert can_jump([1, 1, 1, 0]) is True
    assert can_jump([4, 0, 0, 0, 0]) is True


def test_long_inputs():
    assert can_jump([1] * 10000) is True
    assert can_jump([0] + [1] * 9999) is False
    assert can_jump([10000] + [0] * 9999) is True


def test_matches_brute_force_on_every_small_array():
    from itertools import product
    for length in range(1, 7):
        for nums in product(range(4), repeat=length):
            assert can_jump(list(nums)) == brute_force(nums), nums