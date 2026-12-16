class Solution:
    def calPoints(self, operations: List[str]) -> int:
        ans = []
        for a in operations:
            if a == "D":
                ans.append(2*ans[-1])
            elif a == "+":
                ans.append(ans[-1]+ans[-2])
            elif a == "C":
                ans.pop()
            else:
                ans.append(int(a))
        return sum(ans)