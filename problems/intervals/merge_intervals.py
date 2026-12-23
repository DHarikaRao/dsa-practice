r"""
Problem: Merge Intervals
Topic: intervals
Difficulty: medium
Link: https://leetcode.com/problems/merge-intervals/
Date: 2026-12-23
Hints used: yes 
Time: O(n log n)
Space: O(n) for the result (plus the sort)

Approach
--------
I sort the intervals by start. After sorting, an interval can only overlap the
one just before it in the result. I keep a list of merged intervals and compare
each interval with the last merged one: if its start is at or before that end,
they overlap (touching counts), so I extend the end to the larger of the two
ends. Otherwise I append it as a new interval.

Notes
-----
Pattern: sort first, then one pass comparing with the last result (the base for
Insert Interval, Meeting Rooms and Non-overlapping Intervals).
Use <= when comparing start with the last end, because [1, 4] and [4, 5] must
merge. Use max for the new end, because the next interval can sit completely
inside the last one ([1, 10] and [2, 3]).
I append a new list [start, end], not the input row, so the input is never
changed.
"""
import random


def merge_intervals(intervals):
    merged = []
    for start, end in sorted(intervals, key=lambda interval: interval[0]):
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged


def brute_force(intervals):
    """Merge any two overlapping intervals until none overlap (slow but simple)."""
    items = [list(interval) for interval in intervals]
    changed = True
    while changed:
        changed = False
        for a in range(len(items)):
            for b in range(a + 1, len(items)):
                if items[a][0] <= items[b][1] and items[b][0] <= items[a][1]:
                    items[a] = [min(items[a][0], items[b][0]), max(items[a][1], items[b][1])]
                    del items[b]
                    changed = True
                    break
            if changed:
                break
    return sorted(items)


def test_examples():
    assert merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]
    assert merge_intervals([[1, 4], [4, 5]]) == [[1, 5]]


def test_single_interval():
    assert merge_intervals([[5, 7]]) == [[5, 7]]


def test_interval_inside_another():
    assert merge_intervals([[1, 10], [2, 3]]) == [[1, 10]]
    assert merge_intervals([[2, 3], [1, 10]]) == [[1, 10]]


def test_unsorted_input():
    assert merge_intervals([[8, 10], [1, 3], [15, 18], [2, 6]]) == [[1, 6], [8, 10], [15, 18]]


def test_touching_and_not_touching():
    assert merge_intervals([[1, 2], [2, 3], [3, 4]]) == [[1, 4]]
    assert merge_intervals([[1, 2], [3, 4]]) == [[1, 2], [3, 4]]


def test_duplicates_and_single_point_intervals():
    assert merge_intervals([[1, 1], [1, 1]]) == [[1, 1]]
    assert merge_intervals([[0, 0], [0, 0], [1, 1]]) == [[0, 0], [1, 1]]
    assert merge_intervals([[1, 4], [0, 0]]) == [[0, 0], [1, 4]]


def test_does_not_change_the_input():
    data = [[3, 4], [1, 2], [2, 3]]
    copy = [row[:] for row in data]
    merge_intervals(data)
    assert data == copy


def test_negative_values():
    assert merge_intervals([[-5, -1], [-2, 3], [5, 6]]) == [[-5, 3], [5, 6]]


def test_empty_input():
    assert merge_intervals([]) == []


def test_matches_brute_force_on_random_inputs():
    rng = random.Random(3)
    for _ in range(500):
        intervals = []
        for _ in range(rng.randint(0, 8)):
            a, b = sorted((rng.randint(-5, 10), rng.randint(-5, 10)))
            intervals.append([a, b])
        assert merge_intervals(intervals) == brute_force(intervals), intervals