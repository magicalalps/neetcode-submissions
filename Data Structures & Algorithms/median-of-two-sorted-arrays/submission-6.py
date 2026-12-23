class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        A,B = nums1, nums2
        if len(A) > len(B):
            A,B = B,A
        
        m,n = len(A), len(B)
        half = (m+n)//2

        l, r = 0,m-1
        while True:
            mid1 = (l+r)//2
            mid2 = half - mid1 -2

            left1 = A[mid1] if mid1 >= 0 else float('-inf')
            left2 = B[mid2] if mid2 >= 0 else float('-inf')
            right1 = A[mid1+1] if mid1 + 1 < m else float('inf')
            right2 = B[mid2+1] if mid2+ 1 < n else float('inf')

            if left1 <= right2 and left2 <= right1:
                if (n+m) % 2:
                    return min(right1, right2)
                else:
                    return (min(right1, right2) + max(left1, left2)) / 2
            elif left1 > right2:
                r = mid1 - 1
            else:
                l = mid1 + 1
            
