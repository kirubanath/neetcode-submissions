"""
 j  0 1 2
i 0 1 y (x,y) 
  1 0 1 x
  2 0 0 1  

dp[i][i] = 1
dp[i][j] = 2 + dp[i+1][j-1] | max(dp[i+1][j],dp[i][j-1]) 
"""
class Solution:
    def lps(self,s:str) -> int:
        if not s:
            return 0
            
        n  = len(s)
        dp = [[0 for _ in range(n)] for _ in range(n)]
        for i in range(n):
            dp[i][i] = 1
        
        for i in range(n-1,-1,-1):
            for j in range(i+1,n):
                if s[i] == s[j]:
                    dp[i][j] = 2 + dp[i+1][j-1]
                else:
                    dp[i][j] = max(dp[i+1][j],dp[i][j-1])
        return dp[0][n-1] 
        
    def is_pal(self,s:str) ->bool:
        i,j = 0, len(s)-1
        
        while i < j:
            if s[i] != s[j]:
                return False
            i+=1
            j-=1
        
        return True

    def maxProduct(self, s: str) -> int:

        n = len(s)
        max_product = 0

        for i in range(1,1<<n):
            s1 = ""
            s2 = ""

            for j in range(n):
                if i & (1<<j):
                    s1+=s[j]
                else:
                    s2+=s[j]
            
            if self.is_pal(s1):
                max_product = max(max_product,len(s1)*self.lps(s2))
        
        return max_product
        
        


