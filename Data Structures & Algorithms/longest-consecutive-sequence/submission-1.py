class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numset = set(nums)
        l = 0
        for num in numset:
            if num-1 in numset:
                continue
            else:
                c = 1
                while num+c in numset:
                    c+=1
                l = max(l,c)
        return l

