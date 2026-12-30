"""
217. Contains Duplicate (Easy)
Link: https://leetcode.com/problems/contains-duplicate/

Problem: Return True if any value appears more than once, else False.
Example:
    Input:  nums = [1, 2, 3, 1]
    Output: True
    Input:  nums = [1, 2, 3, 4]
    Output: False

Approach 1 - Brute force: compare every pair with nested loops.
Time:  O(n^2) - checks every pair
Space: O(1)   - no extra structures
"""


"""
Approach 2 - Sorting: sort, then check if any two neighbours are equal.
Time:  O(n log n) - sorting
Space: O(1)       - if sorted in place
"""

"""
Approach 3 - Hash set (OPTIMAL): keep a set of seen numbers; return True if a number is already in it.
Time:  O(n) - one pass, set lookups are O(1)
Space: O(n) - set stores up to n numbers
"""
class Solution(object):
    def containsDuplicate(self, nums):
        seen_set = set()
        for i in nums:
            if i in seen_set:
                return True
            seen_set.add(i)
        return False
        
