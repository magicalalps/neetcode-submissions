class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        if n < 2:
            return 0
        
        arr = [0]*n
        arr[0] = prices[0]
        for i in range(1, n):
            arr[i] = min(arr[i-1], prices[i-1])

        ans = 0
        for i in range(1,n):
            ans = max(ans, prices[i]-arr[i])

        return ans