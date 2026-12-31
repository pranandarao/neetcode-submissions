class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        m = len(grid)
        n = len(grid[0])
        self.m, self.n = m, n

        q = deque()

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    q.append([i, j])

        while q:
            i, j = q.popleft()
            
            if i - 1 >= 0 and grid[i-1][j] == 2147483647:
                grid[i-1][j] = grid[i][j] + 1
                q.append([i - 1, j])
            if i + 1 < self.m and grid[i+1][j] == 2147483647:
                grid[i+1][j] = grid[i][j] + 1
                q.append([i + 1, j])
            if j - 1 >= 0 and grid[i][j-1] == 2147483647:
                grid[i][j-1] = grid[i][j] + 1
                q.append([i, j - 1])
            if j + 1 < self.n and grid[i][j+1] == 2147483647:
                grid[i][j+1] = grid[i][j] + 1
                q.append([i, j + 1])

