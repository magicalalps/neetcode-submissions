class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        n = len(s)
        if n < 2:
            return n
        i , j = 0, 0
        maxf = 0
        ans = 0
        d = {}
        while j < n:
            d[s[j]] = d.get(s[j],0) + 1
            maxf = max(d[s[j]], maxf)
            if j-i+1-maxf <= k:
                ans = max(ans,j-i+1)
            else:
                d[s[i]] -= 1
                i += 1
            j += 1
        return ans