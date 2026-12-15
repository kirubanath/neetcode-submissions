class Solution:
    def maxProduct(self, s: str) -> int:
        def is_pal(s):
            i,j = 0,len(s)-1
            while i < j:
                if s[i] != s[j]:
                    return False
                i+=1
                j-=1
            
            return True


        # All the subsequences of the string
        # We can use binary rep of each position. Since the max index is 11
        # Each bit 1 means that char is activated. so all zeros means empty string
        pal_map = {}
        for i in range(1,2**12):

            # construct the string
            sub = ""
            for j in reversed(range(len(s))):
                if i & (1<<j):
                    sub+=s[j]

            # check if its a palindrome
            if is_pal(sub):
                # add the len to the map
                pal_map[i] = len(sub)

        # Product of all the non overlapping palindrome subsequence
        max_product = 0
        keys = list(pal_map.keys())
        for i in range(len(keys)):
            for j in range(i+1,len(keys)):
                
                # check if the two strings are non overlapping:
                if keys[i] & keys[j] == 0:
                    max_product = max(max_product, pal_map[keys[i]]*pal_map[keys[j]])


        # Max product
        return max_product

       

