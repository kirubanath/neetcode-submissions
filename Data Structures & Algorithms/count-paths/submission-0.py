class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        
        # Dp equation:
        # dp[i][j] = dp[i][j+1] + dp[i+1][j]

        dp = [[0 for _ in range(n)] for _ in range(m)]

        # last row and last col should be filled with 1
        r = m-1
        for c in range(n):
            dp[r][c] = 1
        
        c = n-1
        for r in range(m):
            dp[r][c] = 1
        
        for r in range(m-2,-1,-1):
            for c in range(n-2,-1,-1):
                dp[r][c] = dp[r+1][c] + dp[r][c+1]
        
        return dp[0][0]


