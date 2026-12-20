class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        res = []
        a = b = -1
        for i, (u,v) in enumerate(intervals):
            if a == -1:
                a,b = u,v
            elif u > b:
                res.append([a,b])
                a,b = u,v
            else:
                b = max(b,v)
        if a != -1:
            res.append([a,b])
        return res