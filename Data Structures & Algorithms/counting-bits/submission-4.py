"""
Notice the pattern
0 000 0
1 001 1
2 010 1 (reset)
3 011 2 (sol[1]+1)
4 100 1 (reset)
5 101 2 (sol[1] +1)
6 110 2 (sol[2] +1) 
7 111 3 (sol[3] +1)
8 1000 1 (reset)


"""
class Solution:
    def countBits(self, n: int) -> List[int]:
        if n == 0:
            return [0]
        if n == 1:
            return [0,1]
               
        res = [0,1]

        j = 1
        for i in range(2,n+1):

            # if i is a power of 2 -> Reset
            if i & (i-1) == 0: # only for power of 2 there are no common bits
                res.append(1)

                # reset the pointer back to 1
                j = 1
            else:
                res.append(1 + res[j])
                j+=1
        
        return res



        