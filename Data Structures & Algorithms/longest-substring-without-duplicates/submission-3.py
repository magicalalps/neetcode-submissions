class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        if n < 2:
            return n
        sets = set()
        l = 0
        ans = 0
        for i in range(n):
            while s[i] in sets:
                sets.remove(s[l])
                l += 1
            sets.add(s[i])
            ans = max(ans, i+1-l)
        return ans

