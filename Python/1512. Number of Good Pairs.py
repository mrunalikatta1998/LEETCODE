"""
1512. Number of Good Pairs (Easy)
Link: https://leetcode.com/problems/number-of-good-pairs/

Problem: Count pairs (i, j) with i < j and nums[i] == nums[j].
Example:
    Input:  nums = [1, 2, 3, 1, 1, 3]
    Output: 4
    Pairs:  (0,3), (0,4), (3,4), (2,5)
"""


# Approach 1 - Brute force: check every pair.
# Time:  O(n^2) - nested loops over all pairs
# Space: O(1)   - one counter
class Solution(object):
    def numIdenticalPairs(self, nums):
        count = 0
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] == nums[j]:
                    count += 1
        return count


# Approach 2 - Hash map (optimal): each number pairs with every earlier copy.
# Check before adding, so a number doesn't pair with itself.
# Time:  O(n) - one pass
# Space: O(n) - dict holds up to n different numbers
class Solution(object):
    def numIdenticalPairs(self, nums):
        seen = {}
        count = 0
        for num in nums:
            count += seen.get(num, 0)
            seen[num] = seen.get(num, 0) + 1
        return count
