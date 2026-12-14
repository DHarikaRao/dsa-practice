r"""
Problem: Invert Binary Tree
Topic: trees
Difficulty: easy
Link: https://leetcode.com/problems/invert-binary-tree/
Date: 2026-12-14
Hints used: no 
Time: O(n)
Space: O(h), where h is the height of the tree (recursion stack)

Approach
--------
The mirror of a tree is the same tree with every node's left and right child
swapped. So at each node I invert the left subtree and the right subtree, then
put them back in swapped places. An empty tree (None) is its own mirror, which
stops the recursion.

Notes
-----
Pattern: recursion on a tree (solve the same problem on each child, then
combine). Most tree problems follow this shape.
Python swaps both sides at once, so no temporary variable is needed.
Iterative alternative: use a queue, and for each node popped, swap its children
and push them.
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


def to_list(root):
    """Read a tree back as a level-order list, trimming trailing Nones."""
    out, queue = [], deque([root]) if root else deque()
    while queue:
        node = queue.popleft()
        if node is None:
            out.append(None)
            continue
        out.append(node.val)
        queue.append(node.left)
        queue.append(node.right)
    while out and out[-1] is None:
        out.pop()
    return out


def invert_tree(root):
    if root is None:
        return None
    root.left, root.right = invert_tree(root.right), invert_tree(root.left)
    return root


def test_example():
    assert to_list(invert_tree(build([4, 2, 7, 1, 3, 6, 9]))) == [4, 7, 2, 9, 6, 3, 1]


def test_empty_tree():
    assert invert_tree(None) is None


def test_single_node():
    assert to_list(invert_tree(build([5]))) == [5]


def test_left_chain_becomes_right_chain():
    assert to_list(invert_tree(build([1, 2, None, 3]))) == [1, None, 2, None, 3]


def test_inverting_twice_gives_the_original():
    values = [4, 2, 7, 1, 3, 6, 9]
    assert to_list(invert_tree(invert_tree(build(values)))) == values