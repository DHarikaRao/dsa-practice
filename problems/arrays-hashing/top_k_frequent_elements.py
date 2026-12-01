r"""
Problem: Top K Frequent Elements
Topic: arrays-hashing
Difficulty: medium
Link: https://leetcode.com/problems/top-k-frequent-elements/
Date: 2026-12-01
Hints used: yes
Time: O(n)
Space: O(n)

Approach
--------
First I count how many times each number appears. A number can appear at most
len(nums) times, so I make a list of buckets where bucket i holds the numbers
that appear exactly i times. Then I walk the buckets from the highest count down
and collect numbers until I have k of them.

Notes
-----
Sorting the counts would cost O(n log n). A heap, for example
heapq.nlargest(k, count.keys(), key=count.get), costs O(n log k) and is shorter
to write. Buckets avoid sorting completely because a count is never bigger
than n, so the counts can be used as list positions.
Pattern to remember: when I need "the k most or least of something" I think of
a heap, and when the values are bounded counts I think of buckets.
I looked at the solution for this one, so I will redo it from scratch on the
revision day.
"""

from collections import Counter


def top_k_frequent_elements(nums, k):
    count = Counter(nums)
    buckets = [[] for _ in range(len(nums) + 1)]  # buckets[i] = numbers seen i times
    for num, freq in count.items():
        buckets[freq].append(num)

    result = []
    for freq in range(len(buckets) - 1, 0, -1):
        for num in buckets[freq]:
            result.append(num)
            if len(result) == k:
                return result
    return result


def test_examples():
    assert sorted(top_k_frequent_elements([1, 1, 1, 2, 2, 3], 2)) == [1, 2]


def test_edge_cases():
    assert sorted(top_k_frequent_elements([1, 2, 3], 3)) == [1, 2, 3]               # k equals distinct values
    assert sorted(top_k_frequent_elements([4, 1, -1, 2, -1, 2, 3], 2)) == [-1, 2]  # negative numbers
    assert top_k_frequent_elements([5, 5, 5], 1) == [5]                             # single distinct value
