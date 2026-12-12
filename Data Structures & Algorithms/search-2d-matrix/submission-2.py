class Solution:

    # def pos_to_index(self,pos,cols):
    #     return pos//cols , pos%cols

    # def index_to_pos(self,i,j,cols):
    #     return i*cols + j

    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        M,N = len(matrix), len(matrix[0])
        l = 0
        r = M * N -1

        while l <=r:
            mid = (l+r)//2
            i,j = mid//N , mid%N

            if matrix[i][j] == target:
                return True
            
            if matrix[i][j] < target:
                l = mid+1
            else:
                r = mid-1
        
        return False