"""
DP : 
if grid[i][j] = 0 : dp[i][j] = dp[i+1][j] + dp[i][j+1] 
else dp[i][j] = 0
"""
class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        # Base case: No path
        if obstacleGrid[0][0] == 1 or obstacleGrid[-1][-1] ==1:
            return 0
        
        Rows = len(obstacleGrid)
        Cols = len(obstacleGrid[0])

        dp = [[0]*Cols for _ in range(Rows)]

        r = Rows-1
        obstacle = False
        for c in range(Cols-1,-1,-1):
            if obstacle or obstacleGrid[r][c] == 1:
                dp[r][c] = 0
                obstacle = True
                continue
            
            dp[r][c] = 1
        
        c = Cols-1
        obstacle = False
        for r in range(Rows-1,-1,-1):
            if obstacle or obstacleGrid[r][c] == 1:
                dp[r][c] = 0
                obstacle = True
                continue
            dp[r][c] = 1
        

        for r in range(Rows-2,-1,-1):
            for c in range(Cols-2,-1,-1):
                if obstacleGrid[r][c] == 1:
                    dp[r][c] = 0
                else:
                    dp[r][c] = dp[r][c+1] + dp[r+1][c]

        return dp[0][0]
            