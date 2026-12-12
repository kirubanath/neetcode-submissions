"""
DFS with memoization dict
"""
class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        
        Rows = len(obstacleGrid)
        Cols = len(obstacleGrid[0])

        mp = {(Rows-1,Cols-1) : 1}

        def dfs(r,c):

            # if its out of bounds or obstacle:
            if r> Rows-1 or c > Cols-1 or obstacleGrid[r][c] ==1:
                return 0
            
            # check if we already know the answer:
            if (r,c) in mp:
                return mp[(r,c)]
            
            # recursive call
            mp[(r,c)] = dfs(r+1,c) + dfs(r,c+1)
            
            return mp[(r,c)] 
        
        
        return dfs(0,0)
