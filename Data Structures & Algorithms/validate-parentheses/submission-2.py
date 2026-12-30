class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        for c in s:
            if c in ('(', '{', '['):
                stack.append(c)
            if c == ')':
                if len(stack) == 0:
                    return False
                p = stack.pop()
                if p != '(':
                    return False
            if c == ']':
                if len(stack) == 0:
                    return False
                p = stack.pop()
                if p != '[':
                    return False
            if c == '}':
                if len(stack) == 0:
                    return False
                p = stack.pop()
                if p != '{':
                    return False
        if len(stack) == 0:
            return True
        return False