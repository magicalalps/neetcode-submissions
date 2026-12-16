class Solution:
    def minWindow(self, s: str, t: str) -> str:
        n1 = len(s)
        n2 = len(t)

        dictS, dictT = defaultdict(int), defaultdict(int)

        for ch in t:
            dictT[ch] += 1
        # print(dictT)
        need, have = len(dictT), 0
        # print(need, have)
        res = [-1,-1]
        minlen = float("infinity")
        # print(minlen)

        i = 0
        for j in range(n1):
            dictS[s[j]] += 1

            if s[j] in dictT and dictT[s[j]] == dictS[s[j]]:
                have += 1
            
            while have == need and i <= j:
                if s[i] in dictT and dictS[s[i]] == dictT[s[i]]:
                    have -= 1
                    if j - i + 1 < minlen:
                        res = [i, j]
                        minlen = j - i + 1
                dictS[s[i]] -= 1
                i += 1
        l,r = res
        return s [l : r+1] if minlen != float("infinity") else ""
            

