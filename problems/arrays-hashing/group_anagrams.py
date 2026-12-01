r"""
Problem: Group Anagrams
Topic: arrays-hashing
Difficulty: medium
Link: https://leetcode.com/problems/group-anagrams/
Date: 2026-12-01
Hints used: yes
Time: O(n * k)
Space: O(n * k)

Approach
--------
Anagrams have the same count of every letter, so I use the letter counts as a
label for each word. For every word I count its letters into a list of 26
numbers and turn it into a tuple, because a list cannot be a dictionary key.
Words with the same tuple go into the same group, and at the end I return all
the groups.

Notes
-----
n is the number of words and k is the length of the longest word. Counting the
letters of one word costs O(k), so the total is O(n * k).
The simpler way is to use the sorted word as the key, like "".join(sorted(w)).
It is easier to write, but it costs O(k log k) per word, so O(n * k log k) in
total. My counting version only works for lowercase letters. For other
characters I would use the sorted key.
I looked at the solution for this one, so I will redo it from scratch on the
revision day.
Pattern to remember: when I need to group things that are "the same in some
way", I find what stays the same and use it as the dictionary key.
"""

from collections import defaultdict


def group_anagrams(words):
    groups = defaultdict(list)
    for w in words:
        counts = [0] * 26
        for ch in w:
            counts[ord(ch) - ord("a")] += 1
        groups[tuple(counts)].append(w)
    return list(groups.values())


def normalize(groups):
    # the groups can come back in any order, so sort before comparing
    return sorted(sorted(g) for g in groups)


def test_examples():
    result = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    assert normalize(result) == [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]


def test_edge_cases():
    assert normalize(group_anagrams([""])) == [[""]]                      # empty string
    assert normalize(group_anagrams(["", ""])) == [["", ""]]              # two empty strings
    assert normalize(group_anagrams(["a"])) == [["a"]]                    # single word
    assert normalize(group_anagrams(["abc", "def", "ghi"])) == [["abc"], ["def"], ["ghi"]]  # no anagrams