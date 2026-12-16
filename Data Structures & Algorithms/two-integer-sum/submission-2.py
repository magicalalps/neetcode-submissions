class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d = {}
        for i in range(len(nums)):
            d[nums[i]] = d.get(nums[i],[]) + [i]
        for i in range(len(nums)):
            c = target-nums[i]
            if c in d:
                for j in d[c]:
                    if i != j:
                        return [i,j]
        return []