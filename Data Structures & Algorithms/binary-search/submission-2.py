class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)
        lo = 0
        hi = n-1

        '''
        -1,0,2,4,6,8; Target = 4
         F,F,F,F,T,T
        Predicate: p(x): X > Target
        Get the last F
        '''
    
        while lo < hi:

            mid = lo + (hi-lo+1)//2
            '''
            upper mid since hi is getting updated below
            '''

            if nums[mid] > target:
                hi = mid-1
            else:
                lo = mid
        if nums[lo] == target:
            return lo
        else:
            return -1 
            