class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        m,n = len(matrix), len(matrix[0])
        for i in range(m):
            for j in range(n):
                if matrix[i][j] == 0:
                    for j in range(n):
                        if matrix[i][j]:
                            matrix[i][j] = -1
                    break
        for j in range(n):
            for i in range(m):
                if matrix[i][j] == 0:
                    for i in range(m):
                        if matrix[i][j]:
                            matrix[i][j] = -1
                    break
        for i in range(m):
            for j in range(n):
                if matrix[i][j] == -1:
                    matrix[i][j] = 0
        
            