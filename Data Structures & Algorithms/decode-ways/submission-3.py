class Solution:
    def numDecodings(self, s: str) -> int:
        t = []

        for i in s:
            if i == '0':
                if len(t) == 0:
                    return 0
                t[-1] += i
                if int(t[-1]) > 26:
                    return 0
            else:
                t.append(i)

        t = [int(i) for i in t]
        print(t)
        dp = [0] * len(t)

        def dfs(i):
            if i < len(dp) and dp[i] > 0:
                return dp[i]
            if i == len(t) - 1:
                return 1
            if i == len(t):
                return 1
            if t[i + 1] < 10 and 10 * t[i] + t[i + 1] < 27:
                out = dfs(i + 1) + dfs(i + 2)
                dp[i] = out
                return out
            else:
                out = dfs(i + 1)
                dp[i] = out
                return out
        
        out = dfs(0)
        return out
        