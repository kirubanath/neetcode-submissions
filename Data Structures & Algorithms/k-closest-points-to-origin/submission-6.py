"""
Optimized Quick Select
"""
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        targetIdx = k-1
        distance = lambda x : x[0]**2 + x[1]**2


        def partition(l,r):
            # l,m,r
            m = (l+r) >> 1 # same as (l+r)//2

            if distance(points[l]) > distance(points[m]):
                points[l],points[m] = points[m],points[l]
            
            if distance(points[m]) > distance(points[r]):
                points[m],points[r] = points[r],points[m]
            
            if distance(points[l]) > distance(points[m]):
                points[l],points[m] = points[m],points[l]
            
            # now median is at m, move it to l+1
            points[l+1],points[m] = points[m],points[l+1]

            # Two points from left and right
            i = l+1
            j = r

            while True:

                # Move i
                while distance(points[i+1]) < distance(points[l+1]):
                    i+=1

                # Move j
                while distance(points[j-1]) > distance(points[l+1]):
                    j-=1
                
                # check if they have passed each other
                if i+1 > j-1:
                    break
                
                # Swap if they have not passed each other
                points[i+1],points[j-1] = points[j-1],points[i+1]
                i+=1
                j-=1
            
            # Swap the pivot
            points[l+1],points[j-1] = points[j-1],points[l+1]

            return j-1 #pivot position in the sorted array
        
        def quickSelect(l,r):
            # Base case:
            if l>=r:
                return 
            
            if r-l < 2:
                if distance(points[r]) < distance(points[l]):
                    points[r],points[l] = points[l],points[r]  
                return

            pivotIdx = partition(l,r)

            if pivotIdx == targetIdx:
                return 
            
            if pivotIdx < targetIdx:
                return quickSelect(pivotIdx+1,r)
            
            if pivotIdx > targetIdx:
                return quickSelect(l,pivotIdx-1)
        
        quickSelect(0,len(points)-1)
        return points[:k]