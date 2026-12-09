class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        start,end = newInterval
        res = []
        for i in range(len(intervals)):
            u,v = intervals[i]
            if end < u:
                res.append([start, end])
                start = end = math.inf
            if start > v:
                res.append(intervals[i])
            else:
                start = min(start, u)
                end = max(end, v)
        if start != math.inf:
            res.append([start, end])
        return res