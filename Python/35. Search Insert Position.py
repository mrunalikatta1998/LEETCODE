"""
35. Search Insert Position (Easy)
Link: https://leetcode.com/problems/search-insert-position/

Problem: Given a sorted list and a target, return its index if found, else the index where it would be inserted to keep the list sorted.

Example:
    Input:  nums = [1, 3, 5, 6], target = 5  ->  Output: 2
    Input:  nums = [1, 3, 5, 6], target = 2  ->  Output: 1
    Input:  nums = [1, 3, 5, 6], target = 7  ->  Output: 4
"""


# Approach 1 - Brute force (linear): return the first index whose value is >= target.
# If none, it goes at the end: len(nums).
# Time:  O(n) - may check every item
# Space: O(1)
class Solution(object):
    def searchInsert(self, nums, target):
        for i in range(len(nums)):
            if nums[i] >= target:
                return i
        return len(nums)


# Approach 2 - Binary search (optimal): same as #704, but return left at the end.
# When the loop ends, left sits exactly where the target belongs.
# Time:  O(log n) - search area halves each step
# Space: O(1)
class Solution(object):
    def searchInsert(self, nums, target):
        left = 0
        right = len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            elif target > nums[mid]:
                left = mid + 1
            else:
                right = mid - 1
        return left
