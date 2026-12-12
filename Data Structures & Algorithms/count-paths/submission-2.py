class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        
        # dp[i][j] = dp[i+1][j] + dp[i][j+1]
        prev_row = [1 for _ in range(n)]
        
        
        for _ in range(m-2,-1,-1):
            cur_row  = [0 for _ in range(n)]
            cur_row[-1] = 1  

            for i in range(n-2,-1,-1):
                cur_row[i] = cur_row[i+1] + prev_row[i]
            
            prev_row = cur_row
        
        return prev_row[0]