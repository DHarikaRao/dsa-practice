r"""
Problem: Container With Most Water
Topic: two-pointers
Difficulty: medium
Link: https://leetcode.com/problems/container-with-most-water/
Date: 2026-12-03
Hints used: yes
Time: O(n)
Space: O(1)

Approach
--------
I start with one pointer at each end, which is the widest container. The area is
the distance between the pointers times the shorter of the two lines. After
checking the area I move the pointer at the shorter line inward, and I keep the
best area I have seen. I repeat until the pointers meet.

Notes
-----
The brute force checks every pair of lines, which is O(n^2).
Why I move the shorter line: the water level is limited by the shorter line.
If I moved the taller one inward, the width would shrink and the height limit
would stay the same or get worse, so that container can never be better. Moving
the shorter line is the only move that could find a taller line and a bigger area.
I looked at the solution for this one, so I will redo it from scratch on the
revision day.
Pattern to remember: two pointers from both ends, and move the one that limits
the answer.
"""


def container_with_most_water(heights):
    left, right = 0, len(heights) - 1
    best = 0
    while left < right:
        area = (right - left) * min(heights[left], heights[right])
        best = max(best, area)
        if heights[left] < heights[right]:
            left += 1
        else:
            right -= 1
    return best


def test_examples():
    assert container_with_most_water([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49


def test_edge_cases():
    assert container_with_most_water([1, 1]) == 1                # exactly two lines
    assert container_with_most_water([3, 5]) == 3                # two lines, different heights
    assert container_with_most_water([4, 4, 4, 4]) == 12         # all the same height: 3 * 4
    assert container_with_most_water([5, 4, 3, 2, 1]) == 6       # descending heights
    assert container_with_most_water([1, 2, 3, 4, 5]) == 6       # ascending heights