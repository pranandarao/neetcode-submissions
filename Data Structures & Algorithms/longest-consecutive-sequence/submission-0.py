class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        m = 0

        for i in nums:
            if i - 1 in nums:
                continue
            l = 1
            t = i
            while t + 1 in nums:
                t += 1
                l += 1
            if l > m:
                m = l
        return m