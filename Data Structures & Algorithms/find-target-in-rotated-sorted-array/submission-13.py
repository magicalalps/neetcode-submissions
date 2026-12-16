class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l,r = 0,len(nums)-1
        """
        I will the elimination of sorted half
        """

        while l <= r:
            mid = l + (r-l)//2

            # print(l,r,mid)

            if nums[mid] == target:
                return mid

            '''
            left < mid -> left half is sorted
            if left <= target <= mid : element in left half
            else no need of left half -> eleminate
            '''

            if nums[l] <= nums[mid]:
                if nums[l] <= target < nums[mid]:
                    r = mid-1
                else:
                    l = mid+1

            else:
                '''
                left > mid
                right half after mid is sorted
                if  nums[mid] <= target <= nums[right]: element in right half
                else eleminate right half
                '''
                if nums[mid] < target <= nums[r]:
                    l = mid+1
                else:
                    r = mid-1
            # print(l,r,mid)
        return -1