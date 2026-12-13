r"""
Problem: LRU Cache
Topic: linked-list
Difficulty: medium
Link: https://leetcode.com/problems/lru-cache/
Date: 2026-12-13
Hints used: yes 
Time: O(1) per get and put
Space: O(capacity)

Approach
--------
An OrderedDict is a hash map that remembers the order of its keys. I keep the
most recently used key at the end. get and put both call move_to_end for the
key they touch. When the size goes over capacity, popitem(last=False) removes
the key at the front, which is the least recently used one.

Notes
-----
Pattern: hash map + order of use. OrderedDict is a hash map plus a doubly linked
list inside, which is the structure interviewers want built by hand.
Check `key in self.data`, not the truthiness of the value, because 0 is a valid value.
"""
from collections import OrderedDict


class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.data = OrderedDict()

    def get(self, key):
        if key not in self.data:
            return -1
        self.data.move_to_end(key)
        return self.data[key]

    def put(self, key, value):
        if key in self.data:
            self.data.move_to_end(key)
        self.data[key] = value
        if len(self.data) > self.capacity:
            self.data.popitem(last=False)


def run(capacity, operations):
    cache, results = LRUCache(capacity), []
    for op in operations:
        name, args = op.split("(")
        nums = [int(x) for x in args.rstrip(")").split(",")]
        if name == "put":
            cache.put(*nums)
            results.append(None)
        else:
            results.append(cache.get(*nums))
    return results


def test_example():
    ops = ['put(1, 1)', 'put(2, 2)', 'get(1)', 'put(3, 3)', 'get(2)',
           'put(4, 4)', 'get(1)', 'get(3)', 'get(4)']
    assert run(2, ops) == [None, None, 1, None, -1, None, -1, 3, 4]


def test_updating_a_key_counts_as_a_use():
    ops = ['put(1, 1)', 'put(2, 2)', 'put(1, 10)', 'put(3, 3)', 'get(1)', 'get(2)', 'get(3)']
    assert run(2, ops) == [None, None, None, None, 10, -1, 3]


def test_capacity_one():
    assert run(1, ['put(1, 1)', 'put(2, 2)', 'get(1)', 'get(2)']) == [None, None, -1, 2]


def test_get_on_a_missing_key():
    assert run(2, ['get(5)']) == [-1]