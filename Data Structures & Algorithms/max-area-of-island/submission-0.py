class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        max_size = 0

        self.m = len(grid)
        self.n = len(grid[0])

        def clear(i, j, grid):
            grid[i][j] = 0

            area = 1

            if i - 1 >= 0 and grid[i-1][j] == 1:
                area += clear(i-1, j, grid)
            if i + 1 < self.m and grid[i+1][j] == 1:
                area += clear(i+1, j, grid)
            if j - 1 >= 0 and grid[i][j-1] == 1:
                area += clear(i, j-1, grid)
            if j + 1 < self.n and grid[i][j+1] == 1:
                area += clear(i, j+1, grid)

            return area

        for i in range(self.m):
            for j in range(self.n):
                if grid[i][j] == 1:
                    print('found')
                    area = clear(i, j, grid)
                    print(area)
                    print()
                    max_size = max(max_size, area)
        
        return max_size