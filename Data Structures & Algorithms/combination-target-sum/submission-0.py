class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:

        self.out = []

        def search(ind, s, arr):
            if s < target:
                for i in range(ind, len(nums)):
                    search(i, s + nums[i], arr + [nums[i]])
            if s == target:
                self.out.append(arr)
        
        search(0, 0, [])

        return self.out
        