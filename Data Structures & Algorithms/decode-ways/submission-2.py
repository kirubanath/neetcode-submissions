class Solution:
    def numDecodings(self, s: str) -> int:

        dp = [0]*(len(s)+1)
        dp[-1] = 1 # default final value

        lookup = set(str(x) for x in range(1,27))

        if s[-1] in lookup:
            dp[-2] = 1
        
        for i in range(len(s)-2,-1,-1):
            
            # check one digit
            if s[i] in lookup:
                dp[i]+=dp[i+1]

            # check two digit
            if s[i]+s[i+1] in lookup:
                dp[i]+=dp[i+2]
        
        return dp[0]


        