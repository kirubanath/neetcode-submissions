class Solution:
    def climbStairs(self, n: int) -> int:
        
        # base case:
        if n < 3:
            return n

        
        dp = [1,1,2]

        for i in range(3,n+1):
            dp.append(dp[i-1]+dp[i-2])
        
        return dp[n]




