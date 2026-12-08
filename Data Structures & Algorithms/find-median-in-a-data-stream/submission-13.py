class MedianFinder:
    def __init__(self):
        self.small = []
        self.large = []

    def addNum(self, num: int) -> None:
        if len(self.small) == len(self.large):
            smallest = heapq.heappushpop(self.large, num)
            heapq.heappush_max(self.small, smallest)
        else:
            largest = heapq.heappushpop_max(self.small, num)
            heapq.heappush(self.large, largest)

    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return self.small[0]
        return (self.small[0] + self.large[0]) / 2
