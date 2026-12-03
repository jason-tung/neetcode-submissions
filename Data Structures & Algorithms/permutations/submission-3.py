class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        cur = []
        visited = set()
        def dfs():
            if len(cur) == len(nums):
                res.append([*cur])
                return
            for j in nums:
                if j not in visited:
                    visited.add(j)
                    cur.append(j)
                    dfs()
                    visited.remove(j)
                    cur.pop()
            return res
        return dfs()
            
