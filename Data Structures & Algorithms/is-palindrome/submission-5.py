class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        s1 = []
        for ch in s:
            if (ord('a')-1 < ord(ch) and ord(ch) < ord('z') + 1) or (ord('0')-1 < ord(ch) and ord(ch) < ord('9')+1):
                s1.append(ch)
        n = len(s1)
        if n < 2:
            return True
        lo = 0
        hi = n-1
        while lo < hi:
            if s1[lo] != s1[hi]:
                return False
            else:
                lo += 1
                hi -= 1
        return True