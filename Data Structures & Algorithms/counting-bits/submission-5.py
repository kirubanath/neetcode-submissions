"""
Same solution but instead of using a pointer we using bit_length
"""
class Solution:
    def countBits(self, n: int) -> List[int]:
        if not n:
            return [0]
        
        if n == 1:
            return [0,1]
        
        res = [0,1]
        
        for i in range(2,n+1):

            if i & (i-1) == 0:
                res.append(1)
            else:
                nearest_2power = 1 << i.bit_length()-1
                val = res[i%nearest_2power]
                res.append(1+val)
        
        return res
        