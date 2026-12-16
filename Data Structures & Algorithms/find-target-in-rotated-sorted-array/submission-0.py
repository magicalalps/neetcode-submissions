class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l,r = 0,len(nums)-1
        res = -1
        while l <= r:
            mid = (l+r)//2
            if nums[mid] == target:
                res = mid
                break
            if nums[l] < nums[r]:
                if nums[mid] < target:
                    l = mid+1
                else:
                    r = mid-1
            else:
                if nums[r] < target and nums[mid] > target:
                    r = mid - 1
                elif nums[r] < target and nums[mid] < target and nums[mid] <= nums[r]:
                    r = mid - 1
                elif nums[r] >= target and nums[mid] > target and nums[mid] <= nums[r]:
                    r = mid - 1
                elif nums[r] < target and nums[mid] < target and nums[mid] > nums[r]:
                    l = mid + 1
                elif nums[r] >= target and nums[mid] > target and nums[mid] > nums[r]:
                    l = mid + 1
                elif nums[r] >= target and nums[mid] < target:
                    l = mid + 1
        return res