class Solution:
    def jump(self, nums: List[int]) -> int:
        target = len(nums) - 1

        if len(nums) == 1:
            return 0

        jumps = 0
        # furthest = 0
        curr = 0

        while curr + nums[curr] < target:
            t = curr
            m = curr
            for i in range(curr + 1, min(len(nums),curr + nums[curr] + 1)):
                if i + nums[i] > m:
                    t = i
                    m = i + nums[i]
            curr = t
            jumps += 1
        
        return jumps + 1