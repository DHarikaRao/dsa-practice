r"""
Problem: Best Time to Buy and Sell Stock
Topic: arrays-hashing
Difficulty: easy
Link: https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
Date: 2026-12-03
Hints used: yes
Time: O(n)
Space: O(1)

Approach
--------
I go through the prices once and keep the lowest price seen so far. For each day,
I check what the profit would be if I sold today after buying at that lowest
price, and I keep the best profit. If the price is lower than my lowest, it
becomes the new lowest. If prices only fall, the answer stays 0.

Notes
-----
The brute force tries every buy day with every later sell day, which is O(n^2).
The key point is that for any sell day, the best buy day is simply the lowest
price before it, so I only need to remember one number.
The buy day must come before the sell day, which is why I update the lowest
price as I go and never look ahead.
I looked at the solution for this one, so I will redo it from scratch on the
revision day.
Pattern to remember: keep a running minimum (or maximum) while scanning once.
"""


def best_time_to_buy_and_sell_stock(prices):
    lowest = float("inf")
    best = 0
    for price in prices:
        if price < lowest:
            lowest = price
        else:
            best = max(best, price - lowest)
    return best


def test_examples():
    assert best_time_to_buy_and_sell_stock([7, 1, 5, 3, 6, 4]) == 5
    assert best_time_to_buy_and_sell_stock([7, 6, 4, 3, 1]) == 0


def test_edge_cases():
    assert best_time_to_buy_and_sell_stock([5]) == 0                # a single day
    assert best_time_to_buy_and_sell_stock([1, 2, 3, 4, 5]) == 4    # strictly increasing
    assert best_time_to_buy_and_sell_stock([3, 3, 3]) == 0          # all prices equal
    assert best_time_to_buy_and_sell_stock([3, 2, 6, 1, 4]) == 4    # best buy is not the global lowest
    assert best_time_to_buy_and_sell_stock([5, 1]) == 0             # lowest price comes last