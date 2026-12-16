class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy, ans = prices[0],0
        for i in range(1, len(prices), 1):
            sell = prices[i]
            profit = sell - buy
            ans = max(ans, profit)
            buy = min(buy, prices[i])
        return ans
            
