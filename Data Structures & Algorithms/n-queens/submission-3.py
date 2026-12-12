class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        diag1, diag2, cols = set(), set(), set()
        cur = [['.'] * n for _ in range(n)]
        res= []
        def dfs(row):
            if row == n:
                res.append([''.join(k) for k in cur])
                return
            for col in range(n):
                d1,d2 = row+col, row-col
                if d1 not in diag1 and d2 not in diag2 and col not in cols:
                    diag1.add(d1)
                    diag2.add(d2)
                    cols.add(col)
                    cur[row][col] = 'Q'
                    dfs(row+1)
                    cur[row][col] = '.'
                    diag1.remove(d1)
                    diag2.remove(d2)
                    cols.remove(col)
        dfs(0)
        return res