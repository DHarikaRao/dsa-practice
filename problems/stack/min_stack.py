r"""
Problem: Min Stack
Topic: stack
Difficulty: medium
Link: https://leetcode.com/problems/min-stack/
Date: 2026-12-08
Hints used: yes 
Time: O(1) per operation
Space: O(n)

Approach
--------
I store each item on the stack together with the smallest value seen so far
at that point, as a pair (value, current_min). When I push a new value, its
current_min is the smaller of the new value and the previous top's min. Pop
removes the pair, so the old minimum is restored automatically.

Notes
-----
Pattern: stack with extra information stored alongside each item.
The minimum has to survive pops, so one variable is not enough, because
popping the minimum would leave me without the next smallest value.
Alternative: use two stacks, one for values and one for minimums.
"""


class MinStack:
    def __init__(self):
        self.stack = []  # each item is (value, minimum so far)

    def push(self, x: int) -> None:
        current_min = min(x, self.stack[-1][1]) if self.stack else x
        self.stack.append((x, current_min))

    def pop(self) -> None:
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1][0]

    def get_min(self) -> int:
        return self.stack[-1][1]


def run(operations):
    """Run operations like 'push(-2)' and return the list of results."""
    s = MinStack()
    results = []
    for op in operations:
        if op.startswith("push"):
            s.push(int(op[op.index("(") + 1: op.index(")")]))
            results.append(None)
        elif op == "pop()":
            s.pop()
            results.append(None)
        elif op == "top()":
            results.append(s.top())
        elif op == "get_min()":
            results.append(s.get_min())
    return results


def test_examples():
    ops = ['push(-2)', 'push(0)', 'push(-3)', 'get_min()', 'pop()', 'top()', 'get_min()']
    assert run(ops) == [None, None, None, -3, None, 0, -2]


def test_pop_back_to_one_element():
    assert run(['push(5)', 'push(3)', 'pop()', 'top()', 'get_min()']) == [None, None, None, 5, 5]


def test_duplicate_minimum():
    assert run(['push(1)', 'push(1)', 'get_min()', 'pop()', 'get_min()']) == [None, None, 1, None, 1]


def test_push_new_minimum_then_pop():
    assert run(['push(2)', 'push(0)', 'get_min()', 'pop()', 'get_min()']) == [None, None, 0, None, 2]