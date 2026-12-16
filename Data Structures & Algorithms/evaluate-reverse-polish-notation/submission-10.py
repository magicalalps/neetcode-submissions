class Solution:

    class stack:
        def __init__ (self):
            self.stack = []

        def push(self, a):
            self.stack.append(a)

        def pop(self):
            return self.stack.pop()

    def evalRPN(self, tokens: List[str]) -> int:
        rpn = self.stack()
        for c in tokens:
            if c in "+-*/":
                y = rpn.pop()
                x = rpn.pop()

                if c == "+":
                    rpn.push(x+y)
                elif c == "-":
                    rpn.push(x-y)
                elif c == "*":
                    rpn.push(x*y)
                else:
                    rpn.push(int(x/y))
            else:
                rpn.push(int(c))
        return rpn.pop()


