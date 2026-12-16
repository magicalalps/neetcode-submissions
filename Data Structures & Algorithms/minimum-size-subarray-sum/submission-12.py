class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        i,j = 0,0
        s = 0
        ans = 100001
        # print(i,j,s,ans)
        while i <= j and j < len(nums):
            if s < target:
                s += nums[j]
                j+=1
                # print(i,j,s,ans)
            while s >= target:
                ans = min(ans, j-i)
                s -= nums[i]
                i += 1
                # print(i,j,s,ans)
        if ans < 100001:
            return ans
        else:
            return 0
            