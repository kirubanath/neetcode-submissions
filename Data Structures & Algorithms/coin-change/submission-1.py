class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        
        dp = {}
        def rec(rem):
            if rem == 0:
                return 0
            
            if rem < 0:
                return float("inf")
            
            if rem in dp:
                return dp[rem]
            
            best = float("inf")
            for coin in coins:
                best = min(best, 1+ rec(rem-coin))
            
            dp[rem] = best
            return best
        
        res = rec(amount)

        if res == float("inf"):
            return -1
        
        return res

