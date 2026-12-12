import math
import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        def distance(point):
            return math.sqrt(point[0]**2 + point[1]**2)
        
        maxheap = []

        for point in points:
            dis = distance(point)
            val = [-1*dis, point]
            heapq.heappush(maxheap,val)

            if len(maxheap) > k:
                heapq.heappop(maxheap)
            
        res= []
        for val in maxheap:
            res.append(val[1])
        return res
