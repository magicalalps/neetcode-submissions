class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        dict1 = {}
        i,j = 0,0
        n = len(nums)
        for i in range(n):
            while i < n-j and nums[i] == val:
                nums[i],nums[n-j-1] = nums[n-j-1],nums[i]
                j += 1
        print(nums)
        return n-j
