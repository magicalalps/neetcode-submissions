class Solution:
    def isValid(self, s: str) -> bool:
        arr = []
        mirror = {
            '}':'{',
            ')':'(',
            ']':'['
        }

        for ch in s:
            if ch in mirror:
                if arr and arr[-1] == mirror[ch]:
                    arr.pop()
                else:
                    return False
            else:
                arr.append(ch)
        return True if not arr else False

        