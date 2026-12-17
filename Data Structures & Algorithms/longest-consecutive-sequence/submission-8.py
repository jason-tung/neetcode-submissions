class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        anc, size = {n:n for n in nums}, {n:1 for n in nums}
        def find(u):
            while u != anc[u]:
                anc[u] = anc[anc[u]]
                u = anc[u]
            return u
        def union(u,v):
            u,v = find(u), find(v)
            if u != v:
                if size[v] > size[u]:
                    v,u = u,v
                anc[v] = u
                size[u] += size[v]
        for n in nums:
            if n - 1 in nums:
                union(n, n-1)
            if n + 1 in nums:
                union(n, n+1)
        return max(size.values(), default = 0)