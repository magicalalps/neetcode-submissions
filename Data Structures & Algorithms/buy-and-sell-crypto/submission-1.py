class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        if n < 2:
            return 0
        
        buy = prices[0]
        sell = prices[1]
        ans = 0
        for i in range(1,n):
            buy = min(prices[i-1], buy)
            ans = max(ans, max(0, prices[i]-buy))
        return ans
