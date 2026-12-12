class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distance = lambda p : p[0]**2 + p[1]**2
        def partition(l,r):
        
            pivotdist = distance(points[r])
            
            i = l
            for j in range(l,r):

                if distance(points[j]) < pivotdist:
                    points[i],points[j] = points[j],points[i]
                    i+=1

            #swap the pivot
            points[i],points[r] = points[r],points[i] 
            return i
        
        L,R = 0,len(points)-1
        pivot = R+1 #random high number init

        while pivot !=k:
            pivot = partition(L,R)

            if pivot < k:
                L = pivot+1
            else:
                R = pivot-1
        
        return points[:k]

