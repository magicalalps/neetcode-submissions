class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        n = len(heights)
        maxArea = 0
        for i in range(n):
            a = b = i
            while a >= 0 and heights[a] >= heights[i]:
                a -= 1
            while b < n and heights[b] >= heights[i]:
                b += 1
            maxArea = max(maxArea, heights[i]*(b-a-1))
        return maxArea
