dirs = ((0,1), (1,0), (0, -1), (-1,0))
class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        visited = set()
        m, n = len(grid), len(grid[0])
        mx = 0
        def dfs(i,j):
            visited.add((i,j))
            running_tot = 1
            for di, dj in dirs:
                ni, nj = i + di, j + dj
                if 0 <= ni < m and 0 <= nj < n and (ni, nj) not in visited and grid[ni][nj] == 1:
                    running_tot += dfs(ni, nj)
            return running_tot
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    mx = max(mx, dfs(i,j))
        return mx