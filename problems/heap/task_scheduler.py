r"""
Problem: Task Scheduler
Topic: heap
Difficulty: medium
Link: https://leetcode.com/problems/task-scheduler/
Date: 2026-12-24
Hints used: yes 
Time: O(n) for the formula, O(n log 26) for the heap simulation
Space: O(1) (at most 26 letters)

Approach
--------
Formula: the most frequent task forces the layout. If it appears max_count times,
there are max_count - 1 full "frames" of length n + 1 (the task plus n slots for
others or idle), followed by a last row holding every task that appears max_count
times. So the minimum time is (max_count - 1) * (n + 1) + num_max, where num_max is
how many tasks tie for the highest count. Other tasks fit into the gaps without
adding time. If there are so many tasks that no idle time is needed, the answer is
simply len(tasks), so I return the larger of the two numbers.

Heap simulation (used to check the formula): each time unit, run the task with
the most copies left (max-heap by count). After running it, put it in a cooldown
queue until time + n. When its cooldown ends, it goes back into the heap. If the
heap is empty but tasks are cooling down, that unit is idle.

Notes
-----
Pattern: greedy with the most frequent task first (the heap version) and a
counting formula that shows why it works.
Check the frame count carefully: the last frame is not padded with idle time, which
is why the formula adds num_max instead of multiplying by (n + 1).
max(len(tasks), ...) handles the case where the tasks already fill every slot.
The empty list needs its own check, because max() of nothing fails.
"""
import heapq
import random
from collections import Counter, deque


def least_interval(tasks, n):
    if not tasks:
        return 0
    counts = Counter(tasks)
    max_count = max(counts.values())
    num_max = sum(1 for c in counts.values() if c == max_count)
    return max(len(tasks), (max_count - 1) * (n + 1) + num_max)


def least_interval_heap(tasks, n):
    counts = Counter(tasks)
    heap = [-c for c in counts.values()]
    heapq.heapify(heap)
    cooling = deque()  # (time the task is ready again, remaining count as a negative)
    time = 0
    while heap or cooling:
        time += 1
        if heap:
            remaining = heapq.heappop(heap) + 1  # one copy is done
            if remaining:
                cooling.append((time + n, remaining))
        if cooling and cooling[0][0] == time:
            heapq.heappush(heap, cooling.popleft()[1])
    return time


IMPLEMENTATIONS = [least_interval, least_interval_heap]


def test_examples():
    for f in IMPLEMENTATIONS:
        assert f(["A", "A", "A", "B", "B", "B"], 2) == 8
        assert f(["A", "A", "A", "B", "B", "B"], 0) == 6
        assert f(["A", "A", "A", "A", "A", "A", "B", "C", "D", "E", "F", "G"], 2) == 16


def test_n_equals_zero():
    for f in IMPLEMENTATIONS:
        assert f(list("AABBC"), 0) == 5


def test_all_tasks_different():
    for f in IMPLEMENTATIONS:
        assert f(list("ABCDEF"), 3) == 6


def test_one_task_much_more_frequent():
    for f in IMPLEMENTATIONS:
        assert f(list("AAAAB"), 2) == 10   # A _ _ A _ _ A _ _ A with a B in the first gap
        assert f(list("AAAB"), 3) == 9


def test_single_task_with_a_big_cooldown():
    for f in IMPLEMENTATIONS:
        assert f(["A"], 100) == 1
        assert f(["A", "A"], 2) == 4


def test_empty_list():
    for f in IMPLEMENTATIONS:
        assert f([], 3) == 0


def test_large_input():
    assert least_interval(["A"] * 10000, 1) == 19999
    assert least_interval(["A"] * 10000, 0) == 10000


def test_formula_matches_the_heap_simulation_on_random_inputs():
    rng = random.Random(9)
    for _ in range(500):
        tasks = [rng.choice("ABCD") for _ in range(rng.randint(0, 12))]
        n = rng.randint(0, 4)
        assert least_interval(tasks, n) == least_interval_heap(tasks, n), (tasks, n)