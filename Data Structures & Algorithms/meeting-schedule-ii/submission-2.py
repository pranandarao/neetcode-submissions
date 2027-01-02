"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if len(intervals) == 0:
            return 0
        d = dict()

        for i in intervals:
            d[i.start] = 0
            d[i.end] = 0
        
        l = sorted(list(d.keys()))

        for i in intervals:
            start = i.start
            end = i.end
            for j in l:
                if j >= start and j < end:
                    d[j] += 1
        
        return max(d.values())