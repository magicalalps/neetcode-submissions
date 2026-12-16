class Solution:
    def validPalindrome(self, s: str) -> bool:
        if s == s[::-1]:
            return True
        else:
            n = len(s)
            for i in range(n):
                temp = s[0:i] + s[i+1:n]
                if temp == temp[::-1]:
                    return True
            return False
