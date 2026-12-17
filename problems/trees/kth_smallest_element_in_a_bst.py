r"""
Problem: Kth Smallest Element in a BST
Topic: trees
Difficulty: medium
Link: https://leetcode.com/problems/kth-smallest-element-in-a-bst/
Date: 2026-12-17
Hints used: no
Time: O(h + k)
Space: O(h)

Approach
--------
An in-order traversal of a BST visits values in ascending order. I do it with an
explicit stack, count down k on each visit, and stop when k reaches 0.

Notes
-----
Pattern: iterative in-order traversal.
Stopping early avoids visiting the whole tree.
Follow-up: for frequent queries, store subtree sizes in each node.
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


def kth_smallest(root, k):
    stack, node = [], root
    while stack or node:
        while node:
            stack.append(node)
            node = node.left
        node = stack.pop()
        k -= 1
        if k == 0:
            return node.val
        node = node.right


def test_first_smallest():
    assert kth_smallest(build([3, 1, 4, None, 2]), 1) == 1


def test_middle():
    assert kth_smallest(build([5, 3, 6, 2, 4, None, None, 1]), 3) == 3


def test_k_equals_node_count():
    assert kth_smallest(build([5, 3, 6, 2, 4, None, None, 1]), 6) == 6


def test_right_chain():
    assert kth_smallest(build([1, None, 2, None, 3]), 2) == 2


def test_single_node():
    assert kth_smallest(build([1]), 1) == 1