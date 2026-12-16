class Solution:
    def lps(self,s:str) -> int:
        mp = {}
        def rec(i,j):
            if i > j:
                return 0
            if i == j:
                return 1
            
            if (i,j) in mp:
                return mp[(i,j)]

            if s[i] == s[j]:
                res = 2 + rec(i+1,j-1)
            else:
                res = max(rec(i+1,j),rec(i,j-1))
            
            mp[(i,j)] = res
            return res
        
        return rec(0,len(s)-1)
    
    def is_pal(self,s:str) -> bool:
        i,j = 0, len(s)-1
        while i <j:
            if s[i] != s[j]:
                return False
            i+=1
            j-=1
        return True


    def maxProduct(self, s: str) -> int:

        # Find all pairs of subsctrings that are palindrome 
        n = len(s)
        max_product = 0
        for i in range(1,1<<n):
            string = ""
            comp_string = ""

            for j in reversed(range(n)):
                
                if i & (1<<j): # bit is on
                    
                    string += s[j]
                    
                else:
                    comp_string +=s[j]
                   
            
            # if string is palindrome -> Update the result
            if self.is_pal(string):
  
                product = len(string)*self.lps(comp_string)
                max_product = max(product,max_product)
        
        return max_product




