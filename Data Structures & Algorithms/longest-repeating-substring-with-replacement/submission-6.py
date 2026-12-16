class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        n = len(s)
        while n < 2:
            return n
        l = 0
        uec = {}
        res = 0
        for r in range (n):
            uec[s[r]] = 1 + uec.get(s[r], 0)
            if (r-l+1) - max(uec.values()) > k:
                uec[s[l]] -= 1
                l += 1
            res = max(res, r-l+1)
        return res
            
            