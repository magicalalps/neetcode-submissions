class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        prefix_max = [0]*n
        prefix_max[0] = height[0]
        suffix_max = [0]*n
        suffix_max[n-1] = height[n-1]

        ans = 0

        for i in range(1, n):
            prefix_max[i] = max([height[i-1], prefix_max[i-1]])

        for i in range(n-2,-1, -1):
            suffix_max[i] = max([height[i+1], suffix_max[i+1]])

        for i in range(1, n-1):
            water = min(prefix_max[i], suffix_max[i])-height[i]
            if water < 0:
                continue
            else:
                ans += water
        return ans