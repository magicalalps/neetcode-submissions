class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numset = set(nums)
        l = 0
        for num in nums:
            if num-1 in numset:
                continue
            else:
                curr = num+1
                c = 1
                while curr in numset:
                    c+=1
                    curr+=1
                l = max(l,c)
        return l

