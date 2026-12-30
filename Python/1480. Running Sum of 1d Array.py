"""
1480. Running Sum of 1d Array (Easy)
Link: https://leetcode.com/problems/running-sum-of-1d-array/

Problem: Return a list where each position is the sum of all numbers up to that position.

Example:
    Input:  nums = [1, 2, 3, 4]
    Output: [1, 3, 6, 10]
"""


# Approach 1 - Brute force: for each position, add from the start up to it.
# Time:  O(n^2) - inner loop runs up to n times, for each of n positions
# Space: O(n)   - output list (O(1) extra)
class Solution(object):
    def runningSum(self, nums):
        result = []
        for i in range(len(nums)):
            total = 0
            for j in range(i + 1):
                total += nums[j]
            result.append(total)
        return result


# Approach 2 - Running total (optimal): keep adding as you go.
# Time:  O(n) - one pass
# Space: O(n) - output list (O(1) extra)
class Solution(object):
    def runningSum(self, nums):
        result = []
        total = 0
        for num in nums:
            total += num
            result.append(total)
        return result
