dirs = ((0,1), (0,-1), (1,0), (-1,0))
class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        m, n = len(heights), len(heights[0])
        pac = {(0, j) for j in range(n)} | {(i,0) for i in range(m)}
        atl = {(m-1, j) for j in range(n)} | {(i,n-1) for i in range(m)}
        def expand(visited):
            stack = list(visited)
            while stack:
                i,j = stack.pop()
                for di, dj in dirs:
                    ni, nj =di+i,dj+j
                    if 0<=ni<m and 0<=nj<n and heights[i][j] <= heights[ni][nj] and (ni, nj) not in visited:
                        visited.add((ni,nj))
                        stack.append((ni,nj))
            return visited
        return list(expand(pac) & expand(atl))