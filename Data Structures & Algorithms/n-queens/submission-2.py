class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        res = []
        cur = [['.'] * n for _ in range(n)]
        cols_occupied, lr_diags_occupied, rl_diags_occupied = tuple(set() for _ in range(3))
        def dfs(i):
            if i == n:
                res.append([''.join(row) for row in cur])
                return
            for j in range(n):
                if not (j in cols_occupied or i + j in rl_diags_occupied or i - j in lr_diags_occupied):
                    cols_occupied.add(j)
                    rl_diags_occupied.add(i+j)
                    lr_diags_occupied.add(i-j)
                    cur[i][j] = 'Q'
                    dfs(i+1)
                    cur[i][j] = '.'
                    cols_occupied.remove(j)
                    rl_diags_occupied.remove(i+j)
                    lr_diags_occupied.remove(i-j)
        dfs(0)
        return res