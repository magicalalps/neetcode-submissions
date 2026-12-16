class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        if n < 2:
            return 0
        
        buy = prices[0]
        sell = prices[1]
        ans = max(sell-buy,0)
        for i in range(2,n):
            buy = min(prices[i-1], buy)
            sell = prices[i]
            profit = sell- buy
            ans = max(ans, profit)
        return ans
