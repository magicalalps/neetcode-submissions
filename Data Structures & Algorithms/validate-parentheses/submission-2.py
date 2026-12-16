class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        d = {'(' : ')', '{' : '}', '[' : ']'}
        for a in s:
            if a in d.keys():
                stack.append(a)
            else:
                if len(stack) == 0:
                    return False
                b = stack.pop()
                if d[b] != a:
                    return False
                else:
                    continue
        if len(stack)>0:
            return False
        else:
            return True