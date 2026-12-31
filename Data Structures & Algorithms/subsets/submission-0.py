class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        self.out = []

        def bt(i, arr, nums):
            if i == len(nums):
                self.out.append(arr)
                return
            bt(i + 1, arr + [nums[i]], nums)
            bt(i + 1, arr, nums)

        bt(0, [], nums)

        return self.out
            
