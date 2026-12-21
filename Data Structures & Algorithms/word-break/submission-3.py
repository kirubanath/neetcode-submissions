"""
Idea:
Try matching each word in wordDict against the beginning of the string.
If a word matches, recursively check whether the remaining substring
can be segmented into valid words.
Use memoization to avoid recomputing results for the same substring.
"""
class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        memo = {}

        def rec(s):
            if not s:
                return True
            
            if s in memo:
                return memo[s]
            
            for word in wordDict:
                
                if s.startswith(word):

                    # check the remaining word:
                    if rec(s[len(word):]):
                        memo[s] = True
                        return True
            
            memo[s] = False
            return False
        
        return rec(s)



