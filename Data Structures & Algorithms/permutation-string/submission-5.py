class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n1 = len(s1)
        n2 = len(s2)
        if n1>n2:
            return False
        d1 = {}
        d2 = {}
        i,j = 0,0
        for c in s1:
            d1[c] = d1.get(c,0) + 1
        while j < n1:
            d2[s2[j]] = d2.get(s2[j],0) + 1
            j += 1
        Flag = True
        for c in s1:
            if d1.get(c,0) != d2.get(c,0):
                Flag = False
                break
        if Flag:
            return True
        while j < n2:
            d2[s2[i]] = d2.get(s2[i],0) - 1
            d2[s2[j]] = d2.get(s2[j],0) + 1
            Flag = True
            for c in s1:
                if d1.get(c,0) != d2.get(c,0):
                    Flag = False
                    break
            if Flag:
                return True
            i += 1
            j+= 1
        return False