class Solution:
    # def f(self, s):
    #     # if len(s) <= 1:
    #     #     return True
    #     # if s[0] != s[-1]:
    #     #     return False
    #     # return f(s.substr(1,len(s)-2))
    #     return s == s[::-1]

    def isPalindrome(self, s: str) -> bool:
        # for i in range(len(s)):
        #     if ord(s[i].lower()) < ord('a') or ord(s[i].lower()) > ord('z'):
        #         s[i] == ''
        # print(s)
        # return s == s[::-1]
        if len(s) <= 1:
            return True

        temp = ''

        for a in s:
            if (ord(a.lower()) >= ord('a') and ord(a.lower()) <= ord('z')) or (ord(a.lower()) >= ord('0') and ord(a.lower()) <= ord('9')):
                temp += a.lower()
        return temp == temp[::-1]