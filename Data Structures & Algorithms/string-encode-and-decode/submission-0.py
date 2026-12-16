class Solution:

    def encode(self, strs: List[str]) -> str:
        ans = ""
        for s in strs:
            ans = ans + str(len(s)) + "#" + s
        return ans


    def decode(self, s: str) -> List[str]:
        i,j =0,0
        n = len(s)
        res = []
        while i < n:
            j = i
            while s[j] != "#":
                j += 1
            length = int(s[i:j])
            res.append(s[j+1:j+1+length])
            i = j+1+length
        return res
