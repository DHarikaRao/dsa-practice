r"""
Problem: Daily Temperatures
Topic: stack
Difficulty: medium
Link: https://leetcode.com/problems/daily-temperatures/
Date: 2026-12-08
Hints used: yes
Time: O(n)
Space: O(n)

Approach
--------
I keep a stack of day indices whose warmer day has not been found yet. The
temperatures of those days are always decreasing from bottom to top. When a
new day is warmer than the day on top of the stack, I pop that day and set
its answer to the difference in indices. Then I push the new day. Days left
in the stack at the end never get a warmer day, so their answer stays 0.

Notes
-----
Pattern: monotonic stack (next greater element), the same idea as
"next warmer day". Store indices, not temperatures, because the answer
needs the distance between days. Each index is pushed once and popped at
most once, so the nested while loop is still O(n) overall.
"""


def daily_temperatures(temperatures):
    n = len(temperatures)
    answer = [0] * n
    stack = []  # indices of days still waiting for a warmer day

    for i, temp in enumerate(temperatures):
        while stack and temperatures[stack[-1]] < temp:
            prev = stack.pop()
            answer[prev] = i - prev
        stack.append(i)

    return answer


def test_examples():
    assert daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]


def test_strictly_decreasing():
    assert daily_temperatures([5, 4, 3, 2, 1]) == [0, 0, 0, 0, 0]


def test_all_equal():
    assert daily_temperatures([70, 70, 70]) == [0, 0, 0]


def test_single_day():
    assert daily_temperatures([50]) == [0]


def test_strictly_increasing():
    assert daily_temperatures([1, 2, 3]) == [1, 1, 0]
