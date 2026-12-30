class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # if m < n:
        #     m, n = n, m

        def factorial(num):
            out = 1
            for i in range(1, num + 1):
                out *= i
            return out

        # return (factorial(m-1 + n-1) // factorial(m-1 + n-1 - (n-1))) // 2


        return factorial(m-1 + n-1) // (factorial(m-1) * factorial(n-1))