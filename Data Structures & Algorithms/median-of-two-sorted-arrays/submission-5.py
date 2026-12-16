class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        
        """
        ar1 = [1,3,5]
        ar2 = [6,7]
        arr = [1,3,5,6,7]
        median = 5

        while i+j < (m+n)/2:
            
        """

        m = len(nums1)
        n = len(nums2)
        nums = []
        i,j = 0,0
        while i < m or j < n:
            if i < m and (j == n or nums1[i] < nums2[j]):
                nums.append(nums1[i])
                i += 1
            else:
                nums.append(nums2[j])
                j += 1
        l = n+m
        if l%2 == 0:
            return (nums[l//2] + nums[(l-1)//2])/2
        else:
            return float(nums[l//2])