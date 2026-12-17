r"""
Problem: Lowest Common Ancestor of a BST
Topic: trees
Difficulty: medium
Link: https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/
Date: 2026-12-17
Hints used: yes
Time: O(h)
Space: O(1)

Approach
--------
I start at the root and use the BST property. If both values are smaller than
the current node, I go left. If both are larger, I go right. Otherwise the two
values split here, or one of them is this node, so it is the answer.

Notes
-----
Pattern: walk down a BST, discarding one side at each step.
A node counts as its own descendant.
h is the height: O(log n) if balanced, O(n) if the tree is a chain.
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


def lowest_common_ancestor(root, p, q):
    node = root
    while node:
        if p < node.val and q < node.val:
            node = node.left
        elif p > node.val and q > node.val:
            node = node.right
        else:
            return node.val


TREE = [6, 2, 8, 0, 4, 7, 9, None, None, 3, 5]


def test_root_is_answer():
    assert lowest_common_ancestor(build(TREE), 2, 8) == 6


def test_one_is_ancestor():
    assert lowest_common_ancestor(build(TREE), 2, 4) == 2


def test_same_value():
    assert lowest_common_ancestor(build(TREE), 7, 7) == 7


def test_deep_split():
    assert lowest_common_ancestor(build(TREE), 3, 5) == 4


def test_order_of_values():
    assert lowest_common_ancestor(build(TREE), 9, 7) == 8