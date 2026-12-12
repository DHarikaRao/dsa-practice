r"""
Problem: Reverse Linked List
Topic: linked-list
Difficulty: easy
Link: https://leetcode.com/problems/reverse-linked-list/
Date: 2026-12-12
Hints used: no 
Time: O(n)
Space: O(1) iterative, O(n) recursive (call stack)

Approach
--------
Iterative: I walk down the list with two pointers, prev (the reversed part so
far, starting as None) and current. For each node I first save current.next,
then point current.next back at prev, then move prev and current one step
forward. When current falls off the end, prev is the new head.

Recursive: reverse everything after the head first, then make the second node
point back at the head and set the head's next to None.

Notes
-----
Pattern: pointer reversal on a linked list (the base for reorder list, palindrome
list and reverse nodes in k-group).
The bug to avoid: overwrite current.next before saving it and you lose the rest
of the list. Save it first.
Python's default recursion limit is about 1000, so the recursive version fails on
a 5000-node list. The iterative version is the safe one.
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def build(values):
    """Make a linked list from a Python list and return its head."""
    dummy = ListNode()
    tail = dummy
    for v in values:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next


def to_list(head):
    """Turn a linked list back into a Python list."""
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out


def reverse_list(head):
    prev = None
    current = head

    while current:
        nxt = current.next      # save the rest of the list
        current.next = prev     # point this node backwards
        prev = current          # move prev forward
        current = nxt           # move current forward

    return prev


def reverse_list_recursive(head):
    if head is None or head.next is None:
        return head

    new_head = reverse_list_recursive(head.next)
    head.next.next = head       # the node after head now points back to head
    head.next = None            # head becomes the tail
    return new_head


def test_examples():
    assert to_list(reverse_list(build([1, 2, 3, 4, 5]))) == [5, 4, 3, 2, 1]
    assert to_list(reverse_list(build([1, 2]))) == [2, 1]
    assert to_list(reverse_list_recursive(build([1, 2, 3, 4, 5]))) == [5, 4, 3, 2, 1]


def test_empty_list():
    assert reverse_list(None) is None
    assert reverse_list_recursive(None) is None


def test_one_node():
    assert to_list(reverse_list(build([7]))) == [7]
    assert to_list(reverse_list_recursive(build([7]))) == [7]


def test_two_nodes():
    assert to_list(reverse_list(build([1, 2]))) == [2, 1]
    assert to_list(reverse_list_recursive(build([1, 2]))) == [2, 1]


def test_long_list_iterative():
    values = list(range(5000))
    assert to_list(reverse_list(build(values))) == values[::-1]


def test_recursive_on_a_list_that_fits_the_recursion_limit():
    values = list(range(500))
    assert to_list(reverse_list_recursive(build(values))) == values[::-1]