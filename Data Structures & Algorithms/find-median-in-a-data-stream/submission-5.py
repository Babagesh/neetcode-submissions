import heapq

class MedianFinder:
    # Brute force would be to sort everytime, get middle and then return that
    # The runtime for finding median would be O(1)
    # Runtime for sorting would be n log n
    # Do that n times would be n^2 log n
    # 
    def __init__(self):
        self.minHeap = []
        self.maxHeap = []

    def addNum(self, num: int) -> None:
        if not self.minHeap:
            heapq.heappush(self.minHeap, num)
        else:
            if num > self.minHeap[0]:
                heapq.heappush(self.minHeap, num)
                if len(self.minHeap) > 1 + len(self.maxHeap):
                    heapq.heappush(self.maxHeap, -heapq.heappop(self.minHeap))
            else:
                heapq.heappush(self.maxHeap, -num)
                if len(self.maxHeap) > 1 + len(self.minHeap):
                    heapq.heappush(self.minHeap, -heapq.heappop(self.maxHeap))

    def findMedian(self) -> float:
        if len(self.minHeap) == len(self.maxHeap):
            return (self.minHeap[0] + -self.maxHeap[0]) / 2
        elif len(self.minHeap) > len(self.maxHeap):
            return self.minHeap[0]
        elif len(self.maxHeap) > len(self.minHeap):
            return -self.maxHeap[0]

        