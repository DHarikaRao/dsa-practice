r"""
Problem: Same Tree
Topic: trees
Difficulty: easy
Link: https://leetcode.com/problems/same-tree/
Date: 2026-12-14
Hints used: no
Time: O(n)
Space: O(h), where h is the height of the tree (recursion stack)

Approach
--------
Walk both trees together. If both nodes are None, they match. If only one is
None, the shapes differ. Otherwise the values must be equal, and the left
subtrees and right subtrees must also match.

Notes
-----
Pattern: recursion on two trees at once.
Check the None cases before reading .val, or the code will crash.
"and" stops at the first False, so it skips needless work.
"""
from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def build(values):
    """Build a tree from a level-order list with None for missing children."""
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue, i = deque([root]), 1
    while queue and i < len(values):
        node = queue.popleft()
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    return root


def is_same_tree(p, q):
    if p is None and q is None:
        return True
    if p is None or q is None:
        return False
    return (
        p.val == q.val
        and is_same_tree(p.left, q.left)
        and is_same_tree(p.right, q.right)
    )


def test_example_same():
    assert is_same_tree(build([1, 2, 3]), build([1, 2, 3])) is True


def test_same_values_different_shape():
    assert is_same_tree(build([1, 2]), build([1, None, 2])) is False


def test_both_empty():
    assert is_same_tree(None, None) is True


def test_one_empty():
    assert is_same_tree(build([1]), None) is False


def test_same_shape_different_value():
    assert is_same_tree(build([1, 2, 3]), build([1, 2, 4])) is False