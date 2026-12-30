class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        island_count = 0

        self.m = len(grid)
        self.n = len(grid[0])

        def clear(i, j, grid):
            grid[i][j] = '0'

            if i - 1 >= 0 and grid[i-1][j] == '1':
                clear(i-1, j, grid)
            if i + 1 < self.m and grid[i+1][j] == '1':
                clear(i+1, j, grid)
            if j - 1 >= 0 and grid[i][j-1] == '1':
                clear(i, j-1, grid)
            if j + 1 < self.n and grid[i][j+1] == '1':
                clear(i, j+1, grid)
            
        for i in range(self.m):
            for j in range(self.n):
                if grid[i][j] == '1':
                    island_count += 1
                    clear(i, j, grid)
        
        return island_count