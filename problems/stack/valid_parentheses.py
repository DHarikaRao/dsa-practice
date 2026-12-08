r"""
Problem: Valid Parentheses
Topic: stack
Difficulty: easy
Link: https://leetcode.com/problems/valid-parentheses/
Date: 2026-12-08
Hints used: yes (needed the full solution)
Time: O(n)
Space: O(n)

Approach
--------
The bracket opened last has to be closed first, so I use a stack. I push
every opening bracket. When a closing bracket comes, I check that the stack
is not empty and that its top is the matching opening bracket, then pop it.
At the end the stack must be empty, otherwise some bracket was never closed.

Notes
-----
Pattern: stack (last in, first out), used for matching and nesting problems.
Two things to remember: check "stack is empty" before looking at stack[-1],
and return `not stack` at the end so a lone opening bracket gives False.
Quick shortcut: an odd length can never be valid.
"""


def valid_parentheses(s: str) -> bool:
    if len(s) % 2 == 1:
        return False

    pairs = {')': '(', ']': '[', '}': '{'}
    stack = []

    for ch in s:
        if ch in pairs:
            if not stack or stack[-1] != pairs[ch]:
                return False
            stack.pop()
        else:
            stack.append(ch)

    return not stack


def test_examples():
    assert valid_parentheses("()[]{}") is True
    assert valid_parentheses("(]") is False
    assert valid_parentheses("([)]") is False
    assert valid_parentheses("{[]}") is True


def test_edge_cases():
    assert valid_parentheses("") is True
    assert valid_parentheses(")") is False
    assert valid_parentheses("(") is False
    assert valid_parentheses("((") is False
    assert valid_parentheses("(()") is False