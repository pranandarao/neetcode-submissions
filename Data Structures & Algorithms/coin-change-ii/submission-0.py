class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        coins.sort()

        curr = [0] * (amount + 1)
        prev = [0] * (amount + 1)

        curr[0] = 1
        prev[0] = 1

        for coin in coins[::-1]:
            for i in range(1, len(curr)):
                if i - coin >= 0:
                    curr[i] = prev[i] + curr[i - coin]
                else:
                    curr[i] = prev[i]
            prev = curr
            curr = [0] * (amount + 1)
            curr[0] = 1
        
        return prev[-1]