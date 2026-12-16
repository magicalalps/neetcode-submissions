class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        for i,x in enumerate(position):
            stack.append((x,speed[i]))
        # sorted(iterable, key=func, reverse=True/False)
        # Ex: d = {"a": 3, "b": 1, "c": 2}
        #     sorted(d.items(), key=lambda x: x[1])
        stack.sort()
        x1, s1 = stack.pop()
        ans = 1
        while stack:
            x2 , s2 = stack.pop()
            if (target-x2)/s2 > (target-x1)/s1:
                ans += 1
                x1,s1 = x2,s2
        return ans

