class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        mp = {}
        for num in nums:
            mp[num] = mp.get(num,0)+1

        ans = 0
        streak = 0

        for i in range(len(nums)):
            if nums[i]-1 not in mp:
                length = 1
                streak = 1
                while nums[i] + length in mp:
                    streak += 1
                    length += 1
                ans = max(ans, streak)
        return ans
