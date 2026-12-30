class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        lm = prices[0]
        p = 0
        for i in range(1, len(prices)):
            if prices[i] - lm > p:
                p = prices[i] - lm
            lm  = min(lm, prices[i])
        return p