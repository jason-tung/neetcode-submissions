"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        end = -math.inf
        intervals.sort(key=lambda i: (i.start,i.end))
        for a,b in ((i.start, i.end) for i in intervals):
            if a < end:
                return False
            end = b
        return True