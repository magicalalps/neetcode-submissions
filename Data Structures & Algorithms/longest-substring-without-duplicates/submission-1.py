class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) < 2:
            return len(s)
        i,j = 0,0
        dict1 = {}
        ans = 0
        while j<len(s):
            # print(i,j)
            if s[j] not in dict1 or dict1[s[j]] < i:
                dict1[s[j]] = j
                ans = max(ans, j-i+1)
            else:
                i = dict1[s[j]]+1
                dict1[s[j]] = j
                ans = max(ans, j-i+1)
            # print(ans)
            j += 1
        return ans 