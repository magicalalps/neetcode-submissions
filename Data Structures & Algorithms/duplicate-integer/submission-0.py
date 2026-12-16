class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dict1 = {}
        for item in nums:
            if item in dict1:
                return True
            else:
                dict1[item] = 1
        return False