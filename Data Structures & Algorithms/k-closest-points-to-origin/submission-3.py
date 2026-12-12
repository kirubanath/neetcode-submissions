class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        dVal = lambda x : -1 *(x[0]**2 + x[1]**2)
        heap = []


        for point in points:
            heapq.heappush(heap,(dVal(point),point))

            if len(heap) > k:
                heapq.heappop(heap)
        

        res = []
        for _,point in heap:
            res.append(point)

        
        return res


        
        
        
