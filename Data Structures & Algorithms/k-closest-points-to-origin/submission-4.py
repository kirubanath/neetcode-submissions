"""
Using quick select get the pivot idx == k 
Then everything before it is the answer!
Naive quickselect
"""
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        distance  = lambda x: x[0]**2 + x[1]**2
        targetIdx = k-1

        def quickSelect(l,r):
            if l>r:
                return
            
            swapIdx = l
            for i in range(l,r):
                if distance(points[i]) < distance(points[r]):
                    points[swapIdx],points[i] = points[i],points[swapIdx]
                    swapIdx+=1
            
            points[swapIdx],points[r] = points[r],points[swapIdx]

            if swapIdx == targetIdx:
                return swapIdx
            
            if swapIdx < targetIdx:
                return quickSelect(swapIdx+1,r)
            
            else:
                return quickSelect(l,swapIdx-1)
        
        quickSelect(0,len(points)-1)
        return points[:k]


