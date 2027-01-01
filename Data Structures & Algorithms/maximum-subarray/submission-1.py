class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        l, r = 0, 0
        m = float('-inf')
        s = float('-inf')

        for i in nums:
            s += i
            if i > s:
                s = i
            m = max(s, m)

        return m