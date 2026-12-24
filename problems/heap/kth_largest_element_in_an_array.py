r"""
Problem: Kth Largest Element in an Array
Topic: heap
Difficulty: medium
Link: https://leetcode.com/problems/kth-largest-element-in-an-array/
Date: 2026-12-24
Hints used: yes 
Time: O(n log k)
Space: O(k)

Approach
--------
I keep a min-heap that holds the k largest values seen so far. For each number:
if the heap has fewer than k items, I push it. Otherwise, if the number is larger
than the heap's root (the smallest of the k largest), I replace the root with it.
After one pass, the heap holds the k largest numbers, and its root, the smallest
of them, is the k-th largest overall.

Notes
-----
Pattern: top-K with a heap of size k (a min-heap for the k largest, a max-heap
for the k smallest). The heap stays small, so each step costs O(log k) instead of
sorting everything in O(n log n).
heapq is a min-heap in Python, so heap[0] is the smallest item.
Duplicates count separately, so no set is needed.
heapreplace pops the root and pushes the new value in one O(log k) step.
Alternative: quickselect averages O(n) but is O(n^2) in the worst case and
changes the input order. Sorting and taking nums[-k] is the simplest answer.
"""
import heapq
import random


def find_kth_largest(nums, k):
    heap = []
    for x in nums:
        if len(heap) < k:
            heapq.heappush(heap, x)
        elif x > heap[0]:
            heapq.heapreplace(heap, x)
    return heap[0]


def kth_largest_by_sorting(nums, k):
    return sorted(nums, reverse=True)[k - 1]


def test_examples():
    assert find_kth_largest([3, 2, 1, 5, 6, 4], 2) == 5
    assert find_kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) == 4


def test_k_equals_one():
    assert find_kth_largest([3, 2, 1, 5, 6, 4], 1) == 6


def test_k_equals_length():
    assert find_kth_largest([3, 2, 1, 5, 6, 4], 6) == 1


def test_many_duplicates():
    assert find_kth_largest([5, 5, 5, 5], 3) == 5
    assert find_kth_largest([1, 1, 2, 2, 3, 3], 4) == 2


def test_negative_numbers():
    assert find_kth_largest([-1, -5, -3, -2], 2) == -2
    assert find_kth_largest([0, -1, 1], 3) == -1


def test_single_element():
    assert find_kth_largest([7], 1) == 7


def test_does_not_change_the_input():
    data = [3, 2, 1, 5, 6, 4]
    copy = data[:]
    find_kth_largest(data, 2)
    assert data == copy


def test_matches_sorting_on_random_inputs():
    rng = random.Random(11)
    for _ in range(500):
        nums = [rng.randint(-10, 10) for _ in range(rng.randint(1, 20))]
        k = rng.randint(1, len(nums))
        assert find_kth_largest(nums, k) == kth_largest_by_sorting(nums, k), (nums, k)


def test_large_input():
    nums = list(range(100000))
    random.Random(2).shuffle(nums)
    assert find_kth_largest(nums, 10) == 99990
    assert find_kth_largest(nums, 100000) == 0