class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = []
        suffix = []
        itr = 1
        for i in range(len(nums)):
            prefix.append(itr)
            itr *= nums[i]

        itr = 1
        for i in range(len(nums)-1, -1, -1):
            suffix.append(itr)
            itr *= nums[i]

        ans = []
        for i in range(len(nums)):
            ans.append(prefix[i]*suffix[len(nums)-1-i])

        return ans