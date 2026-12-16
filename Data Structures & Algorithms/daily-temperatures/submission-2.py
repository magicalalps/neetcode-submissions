class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0 for x in temperatures]
        next_high = []
        for i in range(len(temperatures)):
            while next_high and next_high[-1][0] < temperatures[i]:
                print(i)
                t,j = next_high.pop()
                res[j] = i - j
            next_high.append((temperatures[i],i))
        return res
            