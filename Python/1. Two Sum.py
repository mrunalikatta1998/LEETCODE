class Solution(object):
    def twoSum(self, nums, target):
        seen_dict = {}
        for i, number in enumerate(nums):
            need = target - number
            if need in seen_dict:
                return [seen_dict[need], i]
            seen_dict[number] = i
        return []

        
