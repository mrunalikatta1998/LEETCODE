"""
1. Two Sum (Easy)
Link: https://leetcode.com/problems/two-sum/

Problem: Return the indices of the two numbers that add up to target.
Example:
    Input:  nums = [2, 7, 11, 15], target = 9
    Output: [0, 1]

Approach 1 (hash map): store each number's index; for each number, check if target - number was seen.
Time:  O(n) - one pass
Space: O(n) - map stores up to n numbers
"""
class Solution(object):
    def twoSum(self, nums, target):
        seen_dict = {}
        for i, number in enumerate(nums):
            need = target - number
            if need in seen_dict:
                return [seen_dict[need], i]
            seen_dict[number] = i
        return []


"""
Approach 2 (Brute Force): check every pair with nested loops.
Time:  O(n^2) - every pair
Space: O(1) - no extra structures
"""
class Solution(object):
    def twoSum(self, nums, target):
        for i in range(len(nums)):
            for j in range(i+1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i,j]

