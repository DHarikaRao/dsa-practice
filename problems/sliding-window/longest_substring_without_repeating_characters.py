
r"""
Problem: Longest Substring Without Repeating Characters
Topic: sliding-window
Difficulty: medium
Link: https://leetcode.com/problems/longest-substring-without-repeating-characters/
Date: 2026-12-03
Hints used: yes
Time: O(n)
Space: O(k)

Approach
--------
I keep a window [start, i] that has no repeated character, and a dictionary with
the last index where I saw each character. When the next character was already
seen inside the current window, I move start to one position after that earlier
occurrence. After each step I update the longest window length I have seen.

Notes
-----
n is the length of the string and k is the number of different characters.
The brute force checks every substring, which is O(n^2) or worse. The window
never moves backwards, so every character is handled once.
The trap is a character that was seen before the window started, like the second
"a" in "abba". It must not move start backwards, so I only jump when the earlier
index is at or after start.
I looked at the solution for this one, so I will redo it from scratch on the
revision day.
Pattern to remember: a sliding window with a dictionary of last positions.
"""


def longest_substring_without_repeating_characters(s):
    last = {}  # character -> index where I last saw it
    start = 0
    best = 0
    for i, ch in enumerate(s):
        if ch in last and last[ch] >= start:
            start = last[ch] + 1
        last[ch] = i
        best = max(best, i - start + 1)
    return best


def test_examples():
    assert longest_substring_without_repeating_characters("abcabcbb") == 3
    assert longest_substring_without_repeating_characters("bbbbb") == 1
    assert longest_substring_without_repeating_characters("pwwkew") == 3


def test_edge_cases():
    f = longest_substring_without_repeating_characters
    assert f("") == 0               # empty string
    assert f("abcdef") == 6         # all characters unique
    assert f("a b a b") == 3        # spaces count as characters: "a b"
    assert f("!@#!@#") == 3         # symbols
    assert f("abba") == 2           # earlier "a" is outside the window, must not move start back
    assert f("tmmzuxt") == 5        # "mzuxt"
    assert f("dvdf") == 3           # "vdf"