class Solution:
    def countBits(self, n: int) -> List[int]:
        if n == 0:
            return [0]
        
        if n == 1:
            return [0,1]

        res = [0,1]
        j   = 1
        for i in range(2,n+1):

            if i&(i-1) == 0:
                res.append(1)
                j = 1
            
            else:
                res.append(1+res[j])
                j+=1
        
        return res
