class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        d = {}
        for i in range(len(order)):
            d[order[i]] = i+1
        for i in range(len(words)-1):
            w1,w2 = words[i],words[i+1]
            l = min(len(w1),len(w2))
            j = 0
            while j < l:
                if d.get(w1[j]) > d.get(w2[j]):
                    return False
                if d.get(w1[j]) < d.get(w2[j]):
                    break
                else:
                    j += 1
                    continue
            if l == 0 or (j == l and w1[j-1] == w2[j-1]):
                if len(w1) > len(w2):
                    return False
        return True
