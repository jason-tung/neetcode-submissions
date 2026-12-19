dirs = ((0,1), (0,-1), (1,0), (-1,0))
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        m,n = len(grid), len(grid[0])
        q = deque()
        visit_size = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2:
                    q.append((i,j,0))
                    visit_size += 1
                if grid[i][j] == 1:
                    visit_size += 1
        while q:
            i,j,time = q.popleft()
            visit_size -= 1
            if not visit_size:
                return time
            for di, dj in dirs:
                ni, nj = di + i, dj + j 
                if 0 <= ni < m and 0 <= nj < n and grid[ni][nj] == 1:
                    grid[ni][nj] = 2
                    q.append((ni, nj, time + 1))
        return -1 if visit_size else 0
            