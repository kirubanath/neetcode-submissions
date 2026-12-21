"""
Idea : Check if the string starts with a word in the list. If it does move to the next index and check
"""
class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        
        mp = {}

        def rec(s):
            if not s:
                return True
            
            if s in mp:
                return mp[s]
            
            # check every word in the list:
            rem_words=[]
            noMatch = True
            for word in wordDict:
                if s.startswith(word):
                    noMatch = False
                    rem_word = s[len(word):]
                    if not rem_word:
                        mp[s] = True
                        return True
                    rem_words.append(rem_word)
            
            res = False
            for rem_word in rem_words:
                res = res or rec(rem_word)
                if res:
                    mp[s] = True
                    return True
            
            mp[s] = False
            return False
        
        
        return rec(s) 

            






