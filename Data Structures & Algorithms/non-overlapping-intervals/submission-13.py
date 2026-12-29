class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        count = 0
        intervals = sorted(intervals,key=lambda x: x[1])
        merged = []
        for i in range(0,len(intervals)):
            if not merged:
                merged.append(intervals[i])
                continue
            if merged[-1][1] > intervals[i][0] :
                count += 1
            else:
                merged.append(intervals[i])
        return count