class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i, j = 0, len(heights)-1
        ans = 0

        while i < j:
            print(i,j)
            area = min(heights[i],heights[j]) * (j-i)
            ans = max(area, ans)
            if heights[i] < heights[j]:
                i += 1
            else:
                j -= 1
        return ans

