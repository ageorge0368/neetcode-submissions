class MedianFinder:
    # neetcode solution
        # need to review heaps!!
    def __init__(self):
        # adding/removing elements is O(logn)
        # heaps are implemented with arrays or lists, its also called a priority queue
            # p. queues -> smallest (or largest) element is always at the root
        # heap -> COMPLETE binary tree data structure, either a max heap or a min heap
            # COMPLETE -> meaning every level is completely filled, except maybe the last level where all nodes are packed as far to the left as possible
        # min heap -> value of each child is greater than or equal to its parent
            # findMin() in a min heap is O(1)
        # max heap -> value of each child is less than or equal to its parent
            # findMax() in a max heap is O(1)

        # two heaps, large_half -> minHeap, small_half -> maxHeap
        # the heaps should be equal sizes
        self.small = []
        self.large = []

    def addNum(self, num: int) -> None:
        # adding initial num to small heap
        # * -1 to make small heap into a max heap, by default heaps in python are min heaps
            # more negative the value, larger the magnitude, just multiply by -1 again to get actual value
        heapq.heappush(self.small, (num * -1))

        # make sure every number in small heap is <= every num in large heap
        # if the max from the small heap is larger than the min in the large heap, then pop from small heap and move it to the large heap
        if (self.small and self.large and (-1 * self.small[0]) > self.large[0]):
            val = -1 * heapq.heappop(self.small)
            heapq.heappush(self.large, val)

        # uneven size?
        # if small heap has 2 more elements than large heap, pop max from small and place in large
        if len(self.small) > len(self.large) + 1:
            val = -1 * heapq.heappop(self.small)
            heapq.heappush(self.large, val)
        if len(self.large) > len(self.small) + 1:
            val = heapq.heappop(self.large)
            heapq.heappush(self.small, -1 * val)

    def findMedian(self) -> float:
        # odd length
        if len(self.small) > len(self.large):
            return -1 * self.small[0]
        if len(self.large) > len(self.small):
            return self.large[0]
        
        # even length
        return ((-1 * self.small[0]) + self.large[0]) / 2
        