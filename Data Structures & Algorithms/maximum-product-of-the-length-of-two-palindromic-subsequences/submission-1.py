"""
Simple decision Tree

At each index
1. Dont use it
2. Use in first seq
3. Use in second seq
"""
class Solution:
    def maxProduct(self, s: str) -> int:

        def is_pal(s:str) -> bool:
            i,j = 0, len(s)-1
            while i < j:
                if s[i]!=s[j]:
                    return False
                i+=1
                j-=1
            
            return True
        
        max_product = 0 
        def rec(i:int,s1:str,s2:str) -> None:

            # Base case: We checked all indices
            if i == len(s)-1:

                # check if both s1 and s2 are palindromes:
                if is_pal(s1) and is_pal(s2):
                    
                    # Update the result with max product
                    nonlocal max_product
                    max_product = max(max_product, len(s1)*len(s2)) 

                return
            
            # Three decisions at every step
            rec(i+1, s1,s2)
            rec(i+1,s1+s[i+1],s2)
            rec(i+1,s1,s2+s[i+1])
        
        rec(-1,"","")
        return max_product


