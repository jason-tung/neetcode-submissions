dirs = ((0,1), (1,0), (0, -1), (-1,0))
class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        mx = 0 
        visited = set()
        def dfs(i,j):
            tot = 1
            visited.add((i,j))
            for di, dj in dirs:
                ni, nj = i + di, j + dj
                if 0 <= ni < m and 0 <= nj < n and (ni, nj) not in visited and grid[ni][nj] == 1:
                    tot += dfs(ni, nj)
            nonlocal mx
            mx = max(mx, tot)
            return tot
        for i in range(m):
            for j in range(n):
                if (i,j) not in visited and grid[i][j] == 1:
                    dfs(i,j)
        return mx
