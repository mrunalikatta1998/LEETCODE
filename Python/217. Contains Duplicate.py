"""
217. Contains Duplicate (Easy)
Link: https://leetcode.com/problems/contains-duplicate/

Problem: Return True if any value appears more than once, else False.

Example:
    Input:  nums = [1, 2, 3, 1]
    Output: True
    Input:  nums = [1, 2, 3, 4]
    Output: False
"""


# Approach 1 - Brute force: compare every pair with nested loops.
# Time:  O(n^2) - checks every pair
# Space: O(1)   - no extra structures
class Solution(object):
    def containsDuplicate(self, nums):
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] == nums[j]:
                    return True
        return False


# Approach 2 - Sorting: sort, then check if any two neighbours are equal.
# Time:  O(n log n) - sorting
# Space: O(1)       - sorts in place
class Solution(object):
    def containsDuplicate(self, nums):
        nums.sort()
        for i in range(1, len(nums)):
            if nums[i] == nums[i - 1]:
                return True
        return False


# Approach 3 - Hash set (optimal): keep a set of seen numbers.
# Time:  O(n) - one pass, set lookups are O(1)
# Space: O(n) - set stores up to n numbers
class Solution(object):
    def containsDuplicate(self, nums):
        seen = set()
        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        return False
