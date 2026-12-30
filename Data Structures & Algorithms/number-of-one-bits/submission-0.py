class Solution:
    def hammingWeight(self, n: int) -> int:
        out = 0

        for _ in range(32):
            out += n & 1
            n = n >> 1

        return out