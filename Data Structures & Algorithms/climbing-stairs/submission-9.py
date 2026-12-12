class Solution:
    def climbStairs(self, n: int) -> int:
        
        # base case:
        if n < 3:
            return n

        
        prev2 = 1
        prev1 = 2

        for i in range(3,n+1):
            cur = prev1+prev2
            prev1,prev2 = cur,prev1
        
        return cur




