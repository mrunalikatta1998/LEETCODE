"""
704. Binary Search (Easy)
Link: https://leetcode.com/problems/binary-search/

Problem: Given a sorted list nums and a target, return its index, or -1 if not found.
Example:
    Input:  nums = [-1, 0, 3, 5, 9, 12], target = 9
    Output: 4
    Input:  nums = [-1, 0, 3, 5, 9, 12], target = 2
    Output: -1
"""


# Approach 1 - Brute force (linear search): check each item one by one.
# Time:  O(n) - may check every item
# Space: O(1)
class Solution(object):
    def search(self, nums, target):
        for i in range(len(nums)):
            if nums[i] == target:
                return i
        return -1


# Approach 2 - Binary search (optimal): check the middle, throw away half.
# Time:  O(log n) - search area halves each step
# Space: O(1)     - only left, right, mid
class Solution(object):
    def search(self, nums, target):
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
        return -1
