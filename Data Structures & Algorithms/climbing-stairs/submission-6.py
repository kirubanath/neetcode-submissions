class Solution:
    def climbStairs(self, n: int) -> int:

        if n<=2:
            return n
        
        one  = 1
        two  = 2
        
        i = 3
        while i <=n:
            one, two = two, one+two
            i+=1

        return two 