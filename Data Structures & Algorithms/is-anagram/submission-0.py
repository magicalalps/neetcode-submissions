class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        ch_arr = [0 for i in range(26)]

        for c in s:
            ch_arr[ord(c)-ord('a')] += 1
        
        for c in t:
            ch_arr[ord(c)-ord('a')] -= 1

        for i in range(26):
            if ch_arr[i] != 0:
                return False
        return True

        