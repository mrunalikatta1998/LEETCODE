"""
1929. Concatenation of Array (Easy)
Link: https://leetcode.com/problems/concatenation-of-array/

Problem: Return a list that is nums followed by nums again (length 2n).

Example:
    Input:  nums = [1, 2, 1]
    Output: [1, 2, 1, 1, 2, 1]
"""


# Approach 1 - Brute Force - Two loops: copy nums once, then again.
# Time:  O(n) - two loops one after the other (2n)
# Space: O(n) - answer list of 2n items
class Solution(object):
    def getConcatenation(self, nums):
        ans = []
        for i in range(len(nums)):
            ans.append(nums[i])
        for j in range(len(nums)):
            ans.append(nums[j])
        return ans


# Approach 2 - optimal - List + (shortest): join the list with itself.
# Time:  O(n) - Python copies every item
# Space: O(n) - new list of 2n items
class Solution(object):
    def getConcatenation(self, nums):
        return nums + nums
