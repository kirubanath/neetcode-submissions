"""
Idea:
Same as sol 1 but using dp bottom up
"""

class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:

        dp     = [False]*(len(s)+1)
        dp[-1] = True # Signifies final empty string

        # For every index position check and update
        for i in range(len(s)-1,-1,-1):

            # check for every word in wordDict if the string starts with that
            for word in wordDict:
                
                if s[i:].startswith(word):
                    dp[i] = dp[i+len(word)]
                    
                    # if we find that this index works we need to break 
                    if dp[i]:
                        break
                
                
        

        return dp[0]
