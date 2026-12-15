r"""
Problem: Validate Binary Search Tree
Topic: trees
Difficulty: medium
Link: https://leetcode.com/problems/validate-binary-search-tree/
Date: 2026-12-14
Hints used: yes 
Time: O(n)
Space: O(h), where h is the height of the tree

Approach
--------
Checking a node only against its parent is not enough, because a node must be
smaller than every ancestor it sits to the left of and larger than every one it
sits to the right of. So I pass an allowed range (low, high) down the recursion.
A node's value must be strictly between low and high. Going left, the node's
value becomes the new high. Going right, it becomes the new low. An empty tree
is valid.

Notes
-----
Pattern: recursion with bounds carried down (a "validate" problem).
The bounds are strict (< and >), so duplicate values make a tree invalid.
Start with float("-inf") and float("inf"), not -2**31 and 2**31 - 1, or a node
holding the integer limit would be rejected.
Alternative: an in-order traversal of a valid BST is strictly increasing, so I
can check that each value is greater than the previous one.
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


def is_valid_bst(root, low=float("-inf"), high=float("inf")):
    if root is None:
        return True
    if not (low < root.val < high):
        return False
    return (is_valid_bst(root.left, low, root.val)
            and is_valid_bst(root.right, root.val, high))


def test_examples():
    assert is_valid_bst(build([2, 1, 3])) is True
    assert is_valid_bst(build([5, 1, 4, None, None, 3, 6])) is False


def test_duplicate_values():
    assert is_valid_bst(build([2, 2, 2])) is False
    assert is_valid_bst(build([1, 1])) is False
    assert is_valid_bst(build([1, None, 1])) is False


def test_single_node_and_empty_tree():
    assert is_valid_bst(build([5])) is True
    assert is_valid_bst(None) is True


def test_integer_range_bounds():
    assert is_valid_bst(build([-2147483648])) is True
    assert is_valid_bst(build([2147483647])) is True
    assert is_valid_bst(build([0, -2147483648, 2147483647])) is True


def test_violation_deeper_than_the_parent():
    assert is_valid_bst(build([5, 4, 6, None, None, 3, 7])) is False
    assert is_valid_bst(build([10, 5, 15, None, None, 6, 20])) is False