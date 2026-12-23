class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        
        memo = {"":True}

        def recFn(s):
            if s in memo:
                return memo[s]
            
            for word in wordDict:
                if s.startswith(word):
                    if recFn(s[len(word):]):
                        memo[s] = True
                        return True
            memo[s] = False
            return False
        
        return recFn(s)