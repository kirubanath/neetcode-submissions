class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        
        minHeap = [-1*x for x in stones]
        heapq.heapify(minHeap)

        while len(minHeap)>1:
            
            # Take the two heaviest:
            weight1 = heapq.heappop(minHeap)
            weight2 = heapq.heappop(minHeap)

            # smash and add the weight back if its not zero
            if weight1-weight2 < 0: # Here <0 means some stone remained
                heapq.heappush(minHeap,weight1-weight2)

        
        # if no stones remain:
        if not minHeap:
            return 0

        # Final stone remains:
        final_weight = -1 * minHeap.pop()
        return final_weight
