"""
Brute force recursion -> TLE
"""

class Solution:
    mp = {}
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        
        # base case:
        if not text1 or not text2:
            return 0
        
        if (text1,text2) in self.mp:
            return self.mp[(text1,text2)]
        
        # case1 : 
        if text1[0] == text2[0]:
            length = 1 + self.longestCommonSubsequence(text1[1:],text2[1:])
        
        # case2 :
        else:
            l1 = self.longestCommonSubsequence(text1[1:],text2)
            l2 = self.longestCommonSubsequence(text1,text2[1:])
            length =  max(l1,l2)
        
        self.mp[(text1,text2)] = length

        return self.mp[(text1,text2)]
        
