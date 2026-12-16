class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        ans = {}
        for i in range(len(nums)):
            j , k = i+1, len(nums) - 1
            while j<k:
                if nums[i] + nums[j] + nums[k] == 0:
                    if ans.get(tuple([nums[i],nums[j],nums[k]])) == None:
                        ans[tuple([nums[i],nums[j],nums[k]])] = 1
                if nums[i] + nums[j] + nums[k] > 0:
                    k -= 1
                else:
                    j += 1
        output = []
        for key, values in ans.items():
            output.append(list(key))
        return output