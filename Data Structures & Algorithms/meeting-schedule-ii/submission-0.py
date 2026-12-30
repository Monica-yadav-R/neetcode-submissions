"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""
import heapq
class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intervals.sort(key=lambda x:x.start)
        heap = []
        room = 0
        max_room = 0

        for i in range(len(intervals)):
            if not heap:
                heapq.heappush(heap,intervals[i].end)
                room += 1
                continue
            if heap[0] > intervals[i].start:
                heapq.heappush(heap,intervals[i].end)
                room += 1
            else:
                heapq.heappop(heap)
                heapq.heappush(heap,intervals[i].end)
        return len(heap)