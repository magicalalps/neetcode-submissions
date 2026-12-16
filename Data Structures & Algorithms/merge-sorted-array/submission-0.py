class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """

        x,y,z = m-1, n-1, m+n-1

        while(x>=0 and y>=0):
            if nums1[x] > nums2[y]:
                nums1[z] = nums1[x]
                x-=1
                z-=1
            else:
                nums1[z] = nums2[y]
                y-=1
                z-=1
            #print(x,y,z)
            #print(nums1)
        while(x>=0):
            nums1[z] = nums1[x]
            x-=1
            z-=1
            #print(nums1)
        while(y>=0):
            nums1[z] = nums2[y]
            y-=1
            z-=1
            #print(nums1)