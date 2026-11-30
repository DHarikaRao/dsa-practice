r"""
Problem: Valid Anagram
Topic: arrays-hashing
Difficulty: easy
Link: https://leetcode.com/problems/valid-anagram/
Date: 2026-11-30
Hints used: no
Time: O(n)
Space: O(k)

Approach
--------
If the two strings have different lengths they cannot be anagrams, so I return
False right away. Otherwise I count each letter of s in a dictionary, then
subtract one for each letter of t. If the strings are anagrams, every count
ends at exactly 0, so I check all the counts and return False if any is not 0.

Notes
-----
Anagram means both strings have the same letters with the same counts, so
counting is enough, and there is no need to compare every pair of letters.
Sorting both strings and comparing also works, but it costs O(n log n) time.
k is the number of different characters. For lowercase letters it is at most
26, so the space is effectively constant.
Pattern to remember: counting frequencies with a dict is the "have I seen this
and how many times" version of the set idea from Contains Duplicate.
"""


def valid_anagram(s, t):
    if len(s) != len(t):
        return False
    count = {}
    for ch in s:
        count[ch] = count.get(ch, 0) + 1
    for ch in t:
        count[ch] = count.get(ch, 0) - 1
    for c in count.values():
        if c != 0:
            return False
    return True


def test_examples():
    assert valid_anagram("anagram", "nagaram") is True
    assert valid_anagram("rat", "car") is False


def test_edge_cases():
    assert valid_anagram("a", "a") is True         # one letter each
    assert valid_anagram("a", "ab") is False       # different lengths
    assert valid_anagram("aacc", "ccac") is False  # same length, wrong counts
    assert valid_anagram("ab", "ba") is True       # simple swap