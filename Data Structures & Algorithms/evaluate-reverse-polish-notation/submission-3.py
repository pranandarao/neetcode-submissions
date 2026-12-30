class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for t in tokens:
            if t == "+":
                v2 = stack.pop()
                v1 = stack.pop()
                stack.append(v1 + v2)
            elif t == "-":
                v2 = stack.pop()
                v1 = stack.pop()
                stack.append(v1 - v2)
            elif t == "*":
                v2 = stack.pop()
                v1 = stack.pop()
                stack.append(v1 * v2)
            elif t == "/":
                v2 = stack.pop()
                v1 = stack.pop()
                stack.append(int(v1 / v2))
            else:
                stack.append(int(t))
        return stack[-1]