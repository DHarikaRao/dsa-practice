r"""
Problem: Insert Interval
Topic: intervals
Difficulty: medium
Link: https://leetcode.com/problems/insert-interval/
Date: 2026-12-23
Hints used: no
Time: O(n)
Space: O(n) for the result

Approach
--------
The list is already sorted and non-overlapping, so I do one pass in three phases.
Phase 1: copy every interval that ends before the new interval starts. Phase 2:
while an interval starts at or before the new interval's end, it overlaps, so I
widen the new interval to cover it (smaller start, larger end). Then I add the
widened interval. Phase 3: copy all remaining intervals.

Notes
-----
Pattern: three phases by position (before, overlapping, after), the same idea as
Merge Intervals but without sorting, because the input is already sorted.
Phase 1 uses a strict < (ends before the new start), so an interval that only
touches the new one counts as overlapping and gets merged.
I copy each interval into the result so the input is never changed.
Alternative: append the new interval and run Merge Intervals, which is simpler
but costs O(n log n).
"""
import random


def insert_interval(intervals, new_interval):
    result = []
    i, n = 0, len(intervals)
    start, end = new_interval

    while i < n and intervals[i][1] < start:       # entirely before the new interval
        result.append(list(intervals[i]))
        i += 1

    while i < n and intervals[i][0] <= end:        # overlaps the new interval
        start = min(start, intervals[i][0])
        end = max(end, intervals[i][1])
        i += 1
    result.append([start, end])

    while i < n:                                   # entirely after it
        result.append(list(intervals[i]))
        i += 1

    return result


def merge_intervals(intervals):
    """Reference answer: sort and merge (touching intervals merge)."""
    merged = []
    for start, end in sorted(intervals, key=lambda interval: interval[0]):
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged


def test_examples():
    assert insert_interval([[1, 3], [6, 9]], [2, 5]) == [[1, 5], [6, 9]]
    assert insert_interval([[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8]) == [[1, 2], [3, 10], [12, 16]]


def test_empty_list():
    assert insert_interval([], [5, 7]) == [[5, 7]]


def test_new_interval_before_everything():
    assert insert_interval([[3, 5], [6, 7]], [1, 2]) == [[1, 2], [3, 5], [6, 7]]


def test_new_interval_after_everything():
    assert insert_interval([[1, 2], [3, 5]], [6, 8]) == [[1, 2], [3, 5], [6, 8]]


def test_new_interval_swallows_everything():
    assert insert_interval([[2, 3], [4, 5], [6, 7]], [0, 10]) == [[0, 10]]


def test_touching_endpoints_merge():
    assert insert_interval([[3, 5]], [1, 3]) == [[1, 5]]
    assert insert_interval([[3, 5]], [5, 9]) == [[3, 9]]


def test_new_interval_inside_an_existing_one():
    assert insert_interval([[1, 5]], [2, 3]) == [[1, 5]]


def test_does_not_change_the_input():
    data = [[1, 2], [3, 5]]
    copy = [row[:] for row in data]
    new = [4, 6]
    insert_interval(data, new)
    assert data == copy and new == [4, 6]


def test_matches_the_merge_reference_on_random_inputs():
    rng = random.Random(5)
    for _ in range(500):
        k = rng.randint(0, 5)
        points = sorted(rng.sample(range(0, 60), 2 * k))
        intervals = [[points[i], points[i + 1]] for i in range(0, len(points), 2)]
        a, b = sorted((rng.randint(0, 60), rng.randint(0, 60)))
        expected = merge_intervals(intervals + [[a, b]])
        assert insert_interval(intervals, [a, b]) == expected, (intervals, [a, b])