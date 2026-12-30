class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()

        out = []
        def twoSum(l, r, target, nums):
            outp = []
            while l < r:
                if nums[l] + nums[r] < target:
                    l += 1
                elif nums[l] + nums[r] > target:
                    r -= 1
                else:
                    outp.append([nums[l], nums[r]])
                    l += 1
                    r -= 1
            return outp
        
        for i in range(len(nums)):
            t = twoSum(i + 1, len(nums) - 1, 0 - nums[i], nums)
            # print(i , t)
            if t is []:
                continue

            for p in t:
                n = [nums[i], p[0], p[1]]
                if n not in out:
                    out.append(n)
            
        return out