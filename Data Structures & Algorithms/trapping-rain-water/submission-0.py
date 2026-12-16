class Solution:
    def trap(self, height: List[int]) -> int:
        # n = len(height)
        # if n < 3:
        #     return 0
        # i,j = 0,1
        # peaks_index = []
        # while i<j<n:
        #     if height[i] <= height[j]:
        #         i += 1; j += 1
        #     else:
        #         peaks_index.append(i)
        #         i+=1;j+=1
        #         i,j = j,i
        #         if max(i,j) < n

        n = len(height)
        if n < 3:
            return 0
        
        ans = 0

        prefix = [0] * n
        prefix[0] = float('-inf')  # No element before index 0
        for i in range(1, n):
            prefix[i] = max(prefix[i-1], height[i-1])

        suffix = [0] * n
        suffix[-1] = float('-inf')  # No element after last index
        for i in range(n-2, -1, -1):
            suffix[i] = max(suffix[i+1], height[i+1])

        for i in range(n):
            h = min(prefix[i], suffix[i])
            ans += max(0, h-height[i])

        return ans

                