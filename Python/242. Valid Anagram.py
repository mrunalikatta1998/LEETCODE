"""
242. Valid Anagram (Easy)
Link: https://leetcode.com/problems/valid-anagram/

Problem: Return True if t uses exactly the same letters as s, the same number of times.

Example:
    Input:  s = "anagram", t = "nagaram"
    Output: True
    Input:  s = "rat", t = "car"
    Output: False
"""


# Approach 1 - Brute force: for each letter in s, compare its count in s and t.
# Time:  O(n^2) - .count() scans the whole string, inside a loop over n letters
# Space: O(1)   - no extra structures
class Solution(object):
    def isAnagram(self, s, t):
        if len(s) != len(t):
            return False
        for ch in s:
            if s.count(ch) != t.count(ch):
                return False
        return True


# Approach 2 - Sorting: anagrams look identical once their letters are sorted.
# Time:  O(n log n) - sorting both strings
# Space: O(n)       - sorted() builds new lists
class Solution(object):
    def isAnagram(self, s, t):
        return sorted(s) == sorted(t)


# Approach 3 - Hash map (optimal): count letters of each string and compare the counts.
# Time:  O(n) - one pass over each string
# Space: O(1) - at most 26 lowercase letters
class Solution(object):
    def isAnagram(self, s, t):
        def count_chars(word):
            counts = {}
            for ch in word:
                counts[ch] = counts.get(ch, 0) + 1
            return counts
        return count_chars(s) == count_chars(t)
