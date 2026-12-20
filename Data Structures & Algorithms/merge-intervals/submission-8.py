class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        interval_end = [-1] * (max(u for u,_ in intervals) + 2)
        start = end = -1
        res = []
        for u,v in intervals:
            interval_end[u] = max(interval_end[u], v)
        for i in range(len(interval_end)):
            if start != -1 and end < i:
                res.append([start, end])
                start = -1
            if interval_end[i] != -1:
                if start == -1:
                    start, end = i, interval_end[i]
                else:
                    end = max(end, interval_end[i])
        if start != -1:
            res.append([start, end])
        return res
