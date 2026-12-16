class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        rpn = []
        for c in tokens:
            if c in "+-*/":
                y = rpn.pop()
                x = rpn.pop()

                if c == "+":
                    rpn.append(x+y)
                elif c == "-":
                    rpn.append(x-y)
                elif c == "*":
                    rpn.append(x*y)
                else:
                    rpn.append(int(x/y))
            else:
                rpn.append(int(c))
        return rpn.pop()


