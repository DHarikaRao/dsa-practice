r"""
Problem: Coin Change
Topic: dp
Difficulty: medium
Link: https://leetcode.com/problems/coin-change/
Date: 2026-12-21
Hints used: no 
Time: O(amount * number of coins)
Space: O(amount)

Approach
--------
Let best[a] be the fewest coins that make amount a. Then
best[a] = 1 + min(best[a - coin]) over every coin that fits. I start with
best[0] = 0 and everything else as infinity, and fill the table upwards. If
best[amount] is still infinity, the amount cannot be made.

Notes
-----
Pattern: unbounded knapsack, minimising the count.
Greedy (always take the largest coin) fails: for coins [1, 3, 4] and amount 6,
greedy gives 4 + 1 + 1 (3 coins), but 3 + 3 uses 2.
"""


def coin_change(coins, amount):
    INF = float("inf")
    best = [0] + [INF] * amount
    for a in range(1, amount + 1):
        for coin in coins:
            if coin <= a and best[a - coin] + 1 < best[a]:
                best[a] = best[a - coin] + 1
    return -1 if best[amount] == INF else best[amount]


def test_examples():
    assert coin_change([1, 2, 5], 11) == 3
    assert coin_change([2], 3) == -1


def test_amount_zero():
    assert coin_change([1], 0) == 0


def test_greedy_fails():
    assert coin_change([1, 3, 4], 6) == 2


def test_coin_larger_than_amount():
    assert coin_change([5, 10], 3) == -1


def test_large_amount():
    assert coin_change([1, 2, 5], 10000) == 2000