r"""
Problem: Word Break
Topic: dp
Difficulty: medium
Link: https://leetcode.com/problems/word-break/
Date: 2026-12-22
Hints used: yes 
Time: O(len(s) * max_word_length) substring checks, at most O(len(s)^2)
Space: O(len(s))

Approach
--------
can[i] means "the first i characters of s can be split into dictionary words".
can[0] is True because the empty prefix needs no words. For each i, I look for a
split point j before it where can[j] is True and the piece s[j:i] is a word. If
I find one, can[i] is True. The answer is can[len(s)]. I keep the words in a set
for fast lookups, and I only try pieces up to the length of the longest word.

Notes
-----
Pattern: 1D DP over prefixes ("can I build the first i characters?").
Looking up s[j:i] in a set is O(1) on average, but building the slice costs its
length, which is why limiting j to the longest word length helps.
A word can be reused, so I never remove words from the set.
Greedy matching fails here: "catsandog" can start with "cats" but needs "cat" +
"sand" + "og"... and it is still False, while "aaaaaaa" with ["aaaa", "aaa"]
only works if I pick a 3 and then a 4. Trying every split point is the fix.
"""
import random
from functools import lru_cache


def word_break(s, word_dict):
    words = set(word_dict)
    max_len = max((len(w) for w in words), default=0)

    can = [False] * (len(s) + 1)
    can[0] = True

    for i in range(1, len(s) + 1):
        for j in range(max(0, i - max_len), i):
            if can[j] and s[j:i] in words:
                can[i] = True
                break

    return can[len(s)]


def brute_force(s, word_dict):
    """A slow recursive version, used to check the DP version."""
    words = [w for w in set(word_dict) if w]

    @lru_cache(maxsize=None)
    def f(i):
        if i == len(s):
            return True
        return any(s.startswith(w, i) and f(i + len(w)) for w in words)

    return f(0)


def test_examples():
    assert word_break("leetcode", ["leet", "code"]) is True
    assert word_break("applepenapple", ["apple", "pen"]) is True
    assert word_break("catsandog", ["cats", "dog", "sand", "and", "cat"]) is False


def test_word_longer_than_the_string():
    assert word_break("a", ["abc"]) is False
    assert word_break("abc", ["abcd", "abcde"]) is False


def test_reusing_the_same_word():
    assert word_break("aaaaaaa", ["a"]) is True
    assert word_break("abababab", ["ab"]) is True


def test_a_string_that_splits_only_one_way():
    assert word_break("aaaaaaa", ["aaaa", "aaa"]) is True      # 4 + 3
    assert word_break("cars", ["car", "ca", "rs"]) is True      # ca + rs
    assert word_break("catsanddog", ["cat", "cats", "and", "sand", "dog"]) is True


def test_no_split_exists():
    assert word_break("abc", ["a", "b"]) is False
    assert word_break("abc", []) is False


def test_the_whole_string_is_one_word():
    assert word_break("hello", ["hello"]) is True


def test_dp_matches_the_brute_force_version_on_random_inputs():
    rng = random.Random(7)
    for _ in range(500):
        s = "".join(rng.choice("ab") for _ in range(rng.randint(0, 12)))
        words = ["".join(rng.choice("ab") for _ in range(rng.randint(1, 4)))
                 for _ in range(rng.randint(0, 5))]
        assert word_break(s, words) == brute_force(s, words)