class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        if len(piles) > h:
            return -1
        m = -1
        # m = max of piles
        for pile in piles:
            m = max(m, pile)
        # ans = min rate of eating banana
        ans = m
        lo, hi = 1, m
        while lo <= hi:
            mid = lo + (hi-lo)//2
            print(lo, hi,mid)

            sum = 0

            for p in piles:
                sum += (p-1)//mid + 1
            if sum <= h:
                ans = min(ans, mid)
                hi = mid - 1
            else:
                lo = mid + 1
        return ans