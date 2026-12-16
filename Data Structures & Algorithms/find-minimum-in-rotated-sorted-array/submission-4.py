class Solution:
    def findMin(self, nums: List[int]) -> int:
        res = nums[0]
        lo, hi = 0, len(nums)-1
        while lo <= hi:
            if nums[lo] < nums[hi]:
                res = min(nums[lo], res) 
                break

            mid = lo + (hi-lo)// 2
            res = min(nums[mid], res)
            print(lo, hi,mid)
            if nums[mid] > nums[hi]:
                lo = mid+1
            elif nums[mid] < nums[hi]:
                hi = mid-1
            else:
                break
        return res