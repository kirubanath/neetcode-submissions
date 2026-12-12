class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:

        
        smallest = float("inf")

        for s in strs:
            smallest = min(smallest, len(s))
        
        res = ""
        for i in range(smallest):
            target = strs[0][i]
      

            for j in range(1,len(strs)):
                if strs[j][i] != target:
                    
                    return res
            
            res += target
        
        return res

        