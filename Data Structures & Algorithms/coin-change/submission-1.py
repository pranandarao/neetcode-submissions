class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # coins.sort()

        if amount == 0:
            return 0
        
        dp = [0] * (amount + 1)

        for coin in coins:
            if coin <= amount:
                dp[coin] = 1

        for i in range(len(dp)):
            if dp[i] == 0:
                continue
            for coin in coins:
                if i + coin <= amount:
                    if dp[i + coin] == 0:
                        dp[i + coin] = dp[i] + 1
                    else:
                        dp[i + coin] = min(dp[i + coin], dp[i] + 1)
        
        if dp[-1] == 0:
            return -1
        return dp[-1]