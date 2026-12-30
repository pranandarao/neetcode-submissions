class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        out = 0

        for i in range(0, len(nums) + 1):
            out ^= i

        for i in nums:
            out ^= i
        
        return out