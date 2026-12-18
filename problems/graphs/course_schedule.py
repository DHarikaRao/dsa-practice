r"""
Problem: Course Schedule
Topic: graphs
Difficulty: medium
Link: https://leetcode.com/problems/course-schedule/
Date: 2026-12-18
Hints used: yes
Time: O(courses + prerequisites)
Space: O(courses + prerequisites)

Approach
--------
I use Kahn's algorithm. I build a graph with an edge b -> a for each pair [a, b]
and count the in-degree of every course. I start with all courses that have
in-degree 0, and when I take a course I lower the in-degree of the courses that
depend on it. If I can take every course, there is no cycle.

Notes
-----
Pattern: topological sort, which detects a cycle.
A course that requires itself ([[0, 0]]) never reaches in-degree 0, so it
correctly returns False.
Disconnected groups are handled because every in-degree-0 course starts in the
queue.
"""
from collections import deque


def can_finish(num_courses, prerequisites):
    graph = [[] for _ in range(num_courses)]
    indegree = [0] * num_courses
    for a, b in prerequisites:
        graph[b].append(a)
        indegree[a] += 1

    queue = deque(i for i in range(num_courses) if indegree[i] == 0)
    taken = 0
    while queue:
        course = queue.popleft()
        taken += 1
        for nxt in graph[course]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                queue.append(nxt)
    return taken == num_courses


def test_possible():
    assert can_finish(2, [[1, 0]]) is True


def test_cycle():
    assert can_finish(2, [[1, 0], [0, 1]]) is False


def test_no_prerequisites():
    assert can_finish(3, []) is True


def test_self_requirement():
    assert can_finish(1, [[0, 0]]) is False


def test_disconnected_groups():
    assert can_finish(4, [[1, 0], [3, 2]]) is True
    assert can_finish(5, [[1, 0], [3, 2], [2, 3]]) is False