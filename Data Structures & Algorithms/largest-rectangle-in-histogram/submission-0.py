class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        n = len(heights)
        maxArea = 0
        for i in range(n):
            a = b = i
            while a >= 0:
                if heights[a] < heights[i]:
                    break
                else:
                    a -= 1
            while b < n:
                if heights[b] < heights[i]:
                    break
                else:
                    b += 1
            maxArea = max(maxArea, heights[i]*(b-a-1))
        return maxArea
