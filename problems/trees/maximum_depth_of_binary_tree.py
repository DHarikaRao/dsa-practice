r"""
Problem: Maximum Depth of Binary Tree
Topic: trees
Difficulty: easy
Link: https://leetcode.com/problems/maximum-depth-of-binary-tree/
Date: 2026-12-14
Hints used: yes 
Time: O(n)
Space: O(w), where w is the widest level of the tree

Approach
--------
Walk the tree level by level (BFS) with a queue. At the start of each round the
queue holds exactly one level, so I add 1 to the depth, remove every node on
that level and add their children. When the queue is empty, the number of
rounds is the depth.

Notes
-----
Pattern: BFS level by level, using len(queue) to mark where a level ends.
Recursive idea: depth = 1 + max(depth(left), depth(right)). It is shorter, but
a chain of 10^4 nodes exceeds Python's default recursion limit (about 1000).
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


def max_depth(root):
    if root is None:
        return 0
    queue, depth = deque([root]), 0
    while queue:
        depth += 1
        for _ in range(len(queue)):
            node = queue.popleft()
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
    return depth


def test_example_balanced():
    assert max_depth(build([3, 9, 20, None, None, 15, 7])) == 3


def test_example_right_child_only():
    assert max_depth(build([1, None, 2])) == 2


def test_empty_tree():
    assert max_depth(None) == 0


def test_single_node():
    assert max_depth(build([5])) == 1


def test_long_chain():
    root = None
    for _ in range(10_000):
        root = TreeNode(1, root)
    assert max_depth(root) == 10_000