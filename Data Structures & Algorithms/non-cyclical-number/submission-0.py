class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()
        seen.add(n)

        def sumsquare(n):
            out = 0
            for i in str(n):
                out += int(i) ** 2
            return out

        while True:
            t = sumsquare(n)
            if t == 1:
                return True
            if t in seen:
                return False
            seen.add(t)
            n = t
        

