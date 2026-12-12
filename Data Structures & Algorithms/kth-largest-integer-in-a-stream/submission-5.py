class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        
        self.minHeap = nums
        heapq.heapify(self.minHeap)

        self.k = k

        # Remove all the smaller elements and only return k larget:
        while len(self.minHeap) > k:
            heapq.heappop(self.minHeap)

    def add(self, val: int) -> int:

        # Optimization
        # If heap is already of len k and the new val is smaller no need to add at all
        if len(self.minHeap) == self.k and val <= self.minHeap[0]:
            return self.minHeap[0]

        # Add the new element to the heap
        heapq.heappush(self.minHeap,val)

        # Check if we have exceeded the length
        if len(self.minHeap) > self.k:
            # remove the smallest element
            heapq.heappop(self.minHeap)
        
        # Now the smallest element is the Kth larget:
        return self.minHeap[0]
        
