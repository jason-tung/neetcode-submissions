class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        m,n = len(matrix), len(matrix[0])
        for i in range(m):
            for j in range(n):
                if matrix[i][j] == 0:
                    for j2 in range(n):
                        if matrix[i][j2] != 0:
                            matrix[i][j2] = math.inf
                    break
        for j in range(n):
            for i in range(m):
                if matrix[i][j] == 0:
                    for i2 in range(m):
                        if matrix[i2][j] != 0:
                            matrix[i2][j] = math.inf
                    break
        for i in range(m):
            for j in range(n):
                if matrix[i][j] == math.inf:
                    matrix[i][j] = 0
        
            