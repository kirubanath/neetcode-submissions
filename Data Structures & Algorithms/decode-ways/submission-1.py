class Solution:
    def numDecodings(self, s: str) -> int:
        
        memo = {"":1}
        lookup = set(str(x) for x in range(1,27))

        def rec(s):

            if s in memo:
                return memo[s]
            
            res = 0
            if s[0] in lookup:
                res+=rec(s[1:])
            
            if len(s) > 1 and s[0:2] in lookup:
                res += rec(s[2:])
            
            memo[s] = res
            return res
        
        return rec(s)
