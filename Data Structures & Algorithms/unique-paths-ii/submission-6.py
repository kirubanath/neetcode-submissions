class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        
        Rows = len(obstacleGrid)
        Cols = len(obstacleGrid[0])


        prev_row = [0]*Cols
        prev_row[-1] = 1

        for r in range(Rows-1,-1,-1):
            
            # Init cur row
            cur_row = [0]*Cols
            
            # Last Col : no obstacle and there is a path forward
            if not obstacleGrid[r][-1] and prev_row[-1]:
                cur_row[-1]=1

            # DP equation:
            for c in range(Cols-2,-1,-1):
                # check if its an obstacle:
                if obstacleGrid[r][c]:
                    cur_row[c] = 0
                else:
                    cur_row[c] = cur_row[c+1] + prev_row[c]
            
            prev_row = cur_row
        
        return prev_row[0]


            