class MedianFinder:

    def __init__(self):
        self.arr  = []

    def addNum(self, num: int) -> None:
        self.arr.append(num)
        self.arr.sort()
        

    def findMedian(self) -> float:
        if len(self.arr) % 2 != 0:
            return float(self.arr[len(self.arr)//2])
        else:
            median = (self.arr[(len(self.arr) // 2) - 1] + self.arr[len(self.arr) // 2]) / 2.0
            return median
        
        