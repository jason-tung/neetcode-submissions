class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        cur = []
        def dfs(can_open, need_close):
            if not can_open and not need_close:
                res.append(''.join(cur))
                return
            if can_open:
                cur.append('(')
                dfs(can_open-1,need_close+1)
                cur.pop()
            if need_close:
                cur.append(')')
                dfs(can_open, need_close-1)
                cur.pop()
        dfs(n, 0)
        return res