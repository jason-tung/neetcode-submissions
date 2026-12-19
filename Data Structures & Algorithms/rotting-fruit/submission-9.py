dirs = ((0,1), (0,-1), (1,0), (-1,0))
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        m,n = len(grid), len(grid[0])
        q = deque()
        visited = set()
        visit_size = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2:
                    q.append((i,j,0))
                    visited.add((i,j))
                    visit_size += 1
                if grid[i][j] == 1:
                    visit_size += 1
        if visit_size == len(visited):
            return 0
        while q:
            i,j,time = q.popleft()
            for di, dj in dirs:
                ni, nj = di + i, dj + j 
                if 0 <= ni < m and 0 <= nj < n and grid[ni][nj] == 1 and (ni, nj) not in visited:
                    visited.add((ni,nj))
                    if len(visited) == visit_size:
                        return time + 1
                    q.append((ni, nj, time + 1))
        return -1
            