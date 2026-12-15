r"""
Problem: Binary Tree Level Order Traversal
Topic: trees
Difficulty: medium
Link: https://leetcode.com/problems/binary-tree-level-order-traversal/
Date: 2026-12-14
Hints used: yes 
Time: O(n)
Space: O(n)

Approach
--------
I use a queue (breadth-first search). At the start of each level I note how many
nodes are in the queue, since those are exactly the nodes of that level. I pop
that many nodes, record their values, and push their children, which form the
next level. Each finished level becomes one inner list of the answer.

Notes
-----
Pattern: BFS with a level counter (the same template solves right side view,
zigzag order and average of levels).
Take len(queue) before the inner loop, because the queue keeps changing while I
add children.
Use deque.popleft(), which is O(1), not list.pop(0), which is O(n).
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


def level_order(root):
    if root is None:
        return []

    result, queue = [], deque([root])
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        result.append(level)
    return result


def test_example():
    assert level_order(build([3, 9, 20, None, None, 15, 7])) == [[3], [9, 20], [15, 7]]


def test_empty_tree():
    assert level_order(None) == []


def test_single_node():
    assert level_order(build([1])) == [[1]]


def test_skewed_trees():
    assert level_order(build([1, 2, None, 3])) == [[1], [2], [3]]
    assert level_order(build([1, None, 2, None, 3])) == [[1], [2], [3]]


def test_full_tree_and_negative_values():
    assert level_order(build([0, -1, 1, -2, -3, 2, 3])) == [[0], [-1, 1], [-2, -3, 2, 3]]