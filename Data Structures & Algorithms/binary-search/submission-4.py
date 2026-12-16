class Solution:
    def search(self, nums: List[int], target: int) -> int:
        hi = len(nums)-1
        lo = 0
        mid = -1

        while lo <= hi:
            mid = lo + (hi - lo)//2
            if nums[mid] == target:
                return mid
            elif nums[mid] > target:
                hi = mid - 1
            else:
                lo = mid + 1
        return mid if nums[mid] == target else -1