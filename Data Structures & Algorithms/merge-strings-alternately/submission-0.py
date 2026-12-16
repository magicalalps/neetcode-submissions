class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        n = min(len(word1), len(word2))
        i = 0
        ans = ''
        while i<n:
            ans = ans + word1[i] + word2[i]
            i +=1 
        if len(word1) > len(word2):
            ans = ans + word1[n:]
        else:
            ans = ans + word2[n:]
        return ans