r"""
Problem: Longest Increasing Subsequence
Topic: dp
Difficulty: medium
Link: https://leetcode.com/problems/longest-increasing-subsequence/
Date: 2026-12-22
Hints used: yes 
Time: O(n log n) for the main version, O(n^2) for the DP version
Space: O(n)

Approach
--------
O(n^2) DP: dp[i] is the length of the longest increasing subsequence that ends
at index i. For each i I look at every earlier j with nums[j] < nums[i] and take
the best dp[j] + 1. The answer is the largest dp value.

O(n log n): I keep a list "tails" where tails[k] is the smallest possible last
value of an increasing subsequence of length k + 1. For each number I binary
search (bisect_left) for the first tail that is >= the number. If there is none,
the number extends the longest subsequence, so I append it. Otherwise I replace
that tail with the smaller number, which keeps future options open. The length
of tails is the answer.

Notes
-----
Pattern: DP on "best answer ending here", then speed it up with binary search.
tails is NOT the actual subsequence, only the best tail values, but its length
is correct.
Use bisect_left for a strictly increasing subsequence. bisect_right would allow
equal values, which is wrong for this problem (all-equal input must give 1).
"""
import random
from bisect import bisect_left


def length_of_lis(nums):
    tails = []
    for x in nums:
        i = bisect_left(tails, x)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    return len(tails)


def length_of_lis_n2(nums):
    if not nums:
        return 0
    dp = [1] * len(nums)
    for i in range(len(nums)):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)
    return max(dp)


IMPLEMENTATIONS = [length_of_lis, length_of_lis_n2]


def test_examples():
    for f in IMPLEMENTATIONS:
        assert f([10, 9, 2, 5, 3, 7, 101, 18]) == 4
        assert f([0, 1, 0, 3, 2, 3]) == 4
        assert f([7, 7, 7, 7]) == 1


def test_all_equal_values():
    for f in IMPLEMENTATIONS:
        assert f([5] * 50) == 1


def test_strictly_decreasing():
    for f in IMPLEMENTATIONS:
        assert f([5, 4, 3, 2, 1]) == 1


def test_single_element():
    for f in IMPLEMENTATIONS:
        assert f([42]) == 1


def test_empty_list():
    for f in IMPLEMENTATIONS:
        assert f([]) == 0


def test_strictly_increasing():
    for f in IMPLEMENTATIONS:
        assert f(list(range(100))) == 100


def test_negative_numbers_and_duplicates():
    for f in IMPLEMENTATIONS:
        assert f([-2, -1, -1, 0, -3, 1]) == 4  # -2, -1, 0, 1


def test_both_versions_agree_on_random_inputs():
    rng = random.Random(1)
    for _ in range(300):
        nums = [rng.randint(-10, 10) for _ in range(rng.randint(0, 25))]
        assert length_of_lis(nums) == length_of_lis_n2(nums)


def test_longest_allowed_input():
    nums = list(range(2500, 0, -1)) + list(range(1, 2501))
    assert length_of_lis(nums) == 2500