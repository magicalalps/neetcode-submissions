class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        n = len(piles)
        r = max(piles)
        l = 1

        if h == sum(piles):
            return 1

        if h == n:
            return r

        ans = -1

        while l <= r:
            mid = (l+r)//2

            s = sum(math.ceil(x/mid) for x in piles)
            if s > h:
                l = mid + 1
            else:
                ans = mid
                r = mid-1

        return ans