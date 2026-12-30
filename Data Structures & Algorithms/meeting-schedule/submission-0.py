"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        merged = []
        intervals.sort(key = lambda x:x.start)
        for i in range(len(intervals)):
            if not merged:
                merged.append(intervals[i])
                continue
            if merged[-1].end > intervals[i].start:
                return False
            else:
                merged.append(intervals[i])
        return merged == intervals