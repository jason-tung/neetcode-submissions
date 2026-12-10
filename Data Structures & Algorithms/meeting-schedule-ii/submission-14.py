"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        m = 0
        heap = []
        intervals.sort(key=lambda i: (i.start, i.end))
        for i in intervals:
            start, end = i.start, i.end
            heapq.heappush(heap, end) 
            if start >= heap[0]: 
                heapq.heappop(heap)
            m = max(m, len(heap))
        return m