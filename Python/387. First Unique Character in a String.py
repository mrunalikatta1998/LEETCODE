"""
387. First Unique Character in a String (Easy)
Link: https://leetcode.com/problems/first-unique-character-in-a-string/

Problem: Return the index of the first character that appears only once, else -1.

Example:
    Input:  s = "leetcode"
    Output: 0
    Input:  s = "aabb"
    Output: -1
"""


# Approach 1 - (Brute force): for each letter, count it in the whole string.
# Time:  O(n^2) - .count() scans the string, inside a loop over n letters
# Space: O(1)   - no extra structures
class Solution(object):
    def firstUniqChar(self, s):
        for i, ch in enumerate(s):
            if s.count(ch) == 1:
                return i
        return -1


# Approach 2 - Hash map (optimal): count every letter, then find the first with count 1.
# Time:  O(n) - two passes over the string
# Space: O(1) - at most 26 lowercase letters
class Solution(object):
    def firstUniqChar(self, s):
        count = {}
        for ch in s:
            count[ch] = count.get(ch, 0) + 1
        for i, ch in enumerate(s):
            if count[ch] == 1:
                return i
        return -1
