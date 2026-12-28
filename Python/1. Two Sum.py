# O(n) Complexity  - Using HashMap(Dictionary)
class Solution(object):
    def twoSum(self, nums, target):
        seen_dict = {}
        for i, number in enumerate(nums):
            need = target - number
            if need in seen_dict:
                return [seen_dict[need], i]
            seen_dict[number] = i
        return []


# O(n²) Complexity  - Brute Force method (Using nested loops)
class Solution(object):
    def twoSum(self, nums, target):
        for i in range(len(nums)):
            for j in range(i+1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i,j]

